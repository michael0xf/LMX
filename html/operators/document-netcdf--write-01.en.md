# Writing variables — 1

Writing variables — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L70224) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L79809) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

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

- [`document\netcdf\ncmpi_bput_varn`](../../docs/core_catalog/bindings/document.lm2#L81663)

  Begin of nonblocking bput_varn{kind}

  **Call shape [`ncmpi_bput_varn`](../../docs/core_catalog/bindings/document.lm2#L81663):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:3401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3401) · [LMX adapter: document.lm2:81636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81636) · [pnetcdf.h.in:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3404) · [LMX adapter: document.lm2:81636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81636)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d489a3f3f8bb477c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81578)

  **Call shape [`ncmpi_bput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81578):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_double(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3434) · [LMX adapter: document.lm2:81558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81558) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9c086d2c4d853405).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L82082)

  **Call shape [`ncmpi_bput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L82082):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_float(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3429) · [LMX adapter: document.lm2:82062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82062) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c014020c2c7620ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81790)

  **Call shape [`ncmpi_bput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81790):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_int(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3424) · [LMX adapter: document.lm2:81770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81770) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d905af63014756ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81909)

  **Call shape [`ncmpi_bput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81909):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_long(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3463) · [LMX adapter: document.lm2:81889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81889) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7fe2a42d4c487279).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L82043)

  **Call shape [`ncmpi_bput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L82043):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3439) · [LMX adapter: document.lm2:82023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82023) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_64f453586dacbf43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81870)

  **Call shape [`ncmpi_bput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81870):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_schar(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3414) · [LMX adapter: document.lm2:81850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81850) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7ae2e392406aeed1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81539)

  **Call shape [`ncmpi_bput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81539):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_short(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3419) · [LMX adapter: document.lm2:81519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81519) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5a54203c205d7000).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81617)

  **Call shape [`ncmpi_bput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81617):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_text(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3409) · [LMX adapter: document.lm2:81597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81597) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c4ae8332206fcd2d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81830)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_bput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81830):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3445) · [LMX adapter: document.lm2:81809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81809) · [pnetcdf.h.in:3448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3448) · [LMX adapter: document.lm2:81809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81809)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_81893032d9402dcc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81973)

  **Call shape [`ncmpi_bput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81973):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_uint(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3458) · [LMX adapter: document.lm2:81953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81953) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_783ce3aa1892fa46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82575)

  **Call shape [`ncmpi_bput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82575):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_ulonglong(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3468) · [LMX adapter: document.lm2:82555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82555) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_aac5faca08c156a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L81751)

  **Call shape [`ncmpi_bput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L81751):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_ushort(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3453) · [LMX adapter: document.lm2:81731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81731) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_aa88babd117fec23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn`](../../docs/core_catalog/bindings/document.lm2#L81682)

  Begin of nonblocking {iput,iget}_varn{kind}

  **Call shape [`ncmpi_iput_varn`](../../docs/core_catalog/bindings/document.lm2#L81682):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:3255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3255) · [LMX adapter: document.lm2:81636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81636) · [pnetcdf.h.in:3258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3258) · [LMX adapter: document.lm2:81636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81636)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ca23d5acce988e8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81592)

  **Call shape [`ncmpi_iput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81592):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_double(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3293) · [LMX adapter: document.lm2:81558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81558) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c5ff7eac7031f2ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L82096)

  **Call shape [`ncmpi_iput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L82096):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_float(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3288) · [LMX adapter: document.lm2:82062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82062) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d8d9a6a710a8cc91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81804)

  **Call shape [`ncmpi_iput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81804):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_int(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3283) · [LMX adapter: document.lm2:81770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81770) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1c150a1c02d3125e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81923)

  **Call shape [`ncmpi_iput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81923):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_long(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3322) · [LMX adapter: document.lm2:81889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81889) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0771494c9081926b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L82057)

  **Call shape [`ncmpi_iput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L82057):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3298) · [LMX adapter: document.lm2:82023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82023) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6b4c198ed06fb82d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81884)

  **Call shape [`ncmpi_iput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81884):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_schar(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3273) · [LMX adapter: document.lm2:81850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81850) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_db1d7acf14896c7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81553)

  **Call shape [`ncmpi_iput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81553):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_short(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3278) · [LMX adapter: document.lm2:81519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81519) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_261a3a42a1b6b0d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81631)

  **Call shape [`ncmpi_iput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81631):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_text(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3268) · [LMX adapter: document.lm2:81597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81597) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_44d0820f30926459).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81845)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81845):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3304) · [LMX adapter: document.lm2:81809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81809) · [pnetcdf.h.in:3307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3307) · [LMX adapter: document.lm2:81809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81809)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_58b33d86e362f18c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81987)

  **Call shape [`ncmpi_iput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81987):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_uint(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3317) · [LMX adapter: document.lm2:81953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81953) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_47818c2057219698).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82589)

  **Call shape [`ncmpi_iput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82589):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_ulonglong(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3327) · [LMX adapter: document.lm2:82555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82555) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8991e283b28fad1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L81765)

  **Call shape [`ncmpi_iput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L81765):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_ushort(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3312) · [LMX adapter: document.lm2:81731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81731) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_620b7342745f272d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var`](../../docs/core_catalog/bindings/document.lm2#L95773)

  skip all mput/mget APIs as Fortran cannot handle array of buffers

  **Call shape [`ncmpi_mput_var`](../../docs/core_catalog/bindings/document.lm2#L95773):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var(input_ncid input_num input_varids input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3479) · [LMX adapter: document.lm2:95753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95753) · [pnetcdf.h.in:3482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3482) · [LMX adapter: document.lm2:95753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95753)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5bd5328a709ce3f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1`](../../docs/core_catalog/bindings/document.lm2#L95305)

  **Call shape [`ncmpi_mput_var1`](../../docs/core_catalog/bindings/document.lm2#L95305):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1(input_ncid input_num input_varids input_starts input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3553) · [LMX adapter: document.lm2:95283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95283) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b1ec5bb6578e2102).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_all`](../../docs/core_catalog/bindings/document.lm2#L95321)

  **Call shape [`ncmpi_mput_var1_all`](../../docs/core_catalog/bindings/document.lm2#L95321):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_all(input_ncid input_num input_varids input_starts input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3557) · [LMX adapter: document.lm2:95283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95283) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_29039778508dcdce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L91061)

  **Call shape [`ncmpi_mput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L91061):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_double(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3625) · [LMX adapter: document.lm2:91045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91045) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6ccc3eac32ec02a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L91073)

  **Call shape [`ncmpi_mput_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L91073):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_double_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3628) · [LMX adapter: document.lm2:91045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91045) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e29ecdca9278d953).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L91127)

  **Call shape [`ncmpi_mput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L91127):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_float(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3618) · [LMX adapter: document.lm2:91111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91111) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_047179a3394e4fa3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L91139)

  **Call shape [`ncmpi_mput_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L91139):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_float_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3621) · [LMX adapter: document.lm2:91111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91111) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d8b474916c3d9e47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L91193)

  **Call shape [`ncmpi_mput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L91193):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_int(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3597) · [LMX adapter: document.lm2:91177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91177) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d7812b94c1fe4c7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L91205)

  **Call shape [`ncmpi_mput_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L91205):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_int_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3600) · [LMX adapter: document.lm2:91177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91177) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5c78998e3a32efef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L91259)

  **Call shape [`ncmpi_mput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L91259):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_long(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3611) · [LMX adapter: document.lm2:91243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91243) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2dca88be62e59e28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L91271)

  **Call shape [`ncmpi_mput_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L91271):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_long_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3614) · [LMX adapter: document.lm2:91243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91243) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3d214542fac561ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L91326)

  **Call shape [`ncmpi_mput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L91326):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_longlong(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3632) · [LMX adapter: document.lm2:91309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91309) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5fb26715c98c84ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L91339)

  **Call shape [`ncmpi_mput_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L91339):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_longlong_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3635) · [LMX adapter: document.lm2:91309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91309) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b954087e6cec09b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L94876)

  **Call shape [`ncmpi_mput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L94876):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_schar(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3569) · [LMX adapter: document.lm2:94859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94859) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c49a2ae9e11f5988).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L94889)

  **Call shape [`ncmpi_mput_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L94889):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_schar_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3572) · [LMX adapter: document.lm2:94859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94859) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d3cc024f1d24a0ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L94943)

  **Call shape [`ncmpi_mput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L94943):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_short(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3583) · [LMX adapter: document.lm2:94927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94927) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f4675bd1cae52378).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L94955)

  **Call shape [`ncmpi_mput_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L94955):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_short_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3586) · [LMX adapter: document.lm2:94927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94927) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4ee7b4edc2cccbee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L90995)

  **Call shape [`ncmpi_mput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L90995):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_text(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3562) · [LMX adapter: document.lm2:90979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90979) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6121ce1624ebd00d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L91007)

  **Call shape [`ncmpi_mput_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L91007):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_text_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3565) · [LMX adapter: document.lm2:90979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90979) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4e87946d5949e3cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L95012)

  **Call shape [`ncmpi_mput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L95012):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uchar(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3576) · [LMX adapter: document.lm2:94995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94995) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5591b6a446a12a04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L95025)

  **Call shape [`ncmpi_mput_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L95025):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uchar_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3579) · [LMX adapter: document.lm2:94995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94995) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f5c63ff4258e41a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L95082)

  **Call shape [`ncmpi_mput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L95082):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uint(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3604) · [LMX adapter: document.lm2:95065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95065) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_40c29cafc6ff46f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L95095)

  **Call shape [`ncmpi_mput_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L95095):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uint_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3607) · [LMX adapter: document.lm2:95065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95065) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e97c9eb0a22e609b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L95152)

  **Call shape [`ncmpi_mput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L95152):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ulonglong(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3639) · [LMX adapter: document.lm2:95135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95135) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bb608f75ecf136f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L95165)

  **Call shape [`ncmpi_mput_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L95165):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ulonglong_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3642) · [LMX adapter: document.lm2:95135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95135) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_87e5622189b3f798).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L95222)

  **Call shape [`ncmpi_mput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L95222):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ushort(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3590) · [LMX adapter: document.lm2:95205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95205) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_806b2f9e577744e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L95235)

  **Call shape [`ncmpi_mput_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L95235):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ushort_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3593) · [LMX adapter: document.lm2:95205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95205) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_86f7aaf380ae2f42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_all`](../../docs/core_catalog/bindings/document.lm2#L95787)

  **Call shape [`ncmpi_mput_var_all`](../../docs/core_catalog/bindings/document.lm2#L95787):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_all(input_ncid input_num input_varids input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3486) · [LMX adapter: document.lm2:95753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95753) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_be85d52947ce11f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_double`](../../docs/core_catalog/bindings/document.lm2#L90689)

  **Call shape [`ncmpi_mput_var_double`](../../docs/core_catalog/bindings/document.lm2#L90689):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_double(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3536) · [LMX adapter: document.lm2:90676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90676) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_27a3fd26a13c4471).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L90699)

  **Call shape [`ncmpi_mput_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L90699):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_double_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3538) · [LMX adapter: document.lm2:90676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90676) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56325266dff6a566).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_float`](../../docs/core_catalog/bindings/document.lm2#L90745)

  **Call shape [`ncmpi_mput_var_float`](../../docs/core_catalog/bindings/document.lm2#L90745):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_float(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3531) · [LMX adapter: document.lm2:90732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90732) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b427e7f9c9a6acf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L90755)

  **Call shape [`ncmpi_mput_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L90755):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_float_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3533) · [LMX adapter: document.lm2:90732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90732) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7d6de66e1037f8ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_int`](../../docs/core_catalog/bindings/document.lm2#L90801)

  **Call shape [`ncmpi_mput_var_int`](../../docs/core_catalog/bindings/document.lm2#L90801):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_int(input_ncid input_num input_varids input_buf)
  ```

  <a id="worked-capi_a9191ae210bf2798"></a>
  **LMX example · `ncmpi_mput_var_int`**

  Check whether `ncmpi_mput_var_int` succeeded.

  ```lm2
  int: status := document\netcdf\pnetcdf\ncmpi_mput_var_int(ncid num varids buf)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:3516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3516) · [LMX adapter: document.lm2:90788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90788) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a9191ae210bf2798).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L90811)

  **Call shape [`ncmpi_mput_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L90811):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_int_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3518) · [LMX adapter: document.lm2:90788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90788) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3881825fe64f4b7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_long`](../../docs/core_catalog/bindings/document.lm2#L90857)

  **Call shape [`ncmpi_mput_var_long`](../../docs/core_catalog/bindings/document.lm2#L90857):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_long(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3526) · [LMX adapter: document.lm2:90844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90844) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ee9708e2c7aa0faf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L90867)

  **Call shape [`ncmpi_mput_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L90867):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_long_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3528) · [LMX adapter: document.lm2:90844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90844) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ab378e11f8fa7604).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L90914)

  **Call shape [`ncmpi_mput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L90914):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_longlong(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3541) · [LMX adapter: document.lm2:90900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90900) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0e1302ba884922d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L90925)

  **Call shape [`ncmpi_mput_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L90925):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_longlong_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3543) · [LMX adapter: document.lm2:90900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90900) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0f99a1b1b54bb835).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L95403)

  **Call shape [`ncmpi_mput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L95403):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_schar(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3495) · [LMX adapter: document.lm2:95389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95389) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_120135ff0240f097).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L95414)

  **Call shape [`ncmpi_mput_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L95414):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_schar_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3497) · [LMX adapter: document.lm2:95389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95389) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5eca4c1663e70361).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_short`](../../docs/core_catalog/bindings/document.lm2#L95460)

  **Call shape [`ncmpi_mput_var_short`](../../docs/core_catalog/bindings/document.lm2#L95460):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_short(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3505) · [LMX adapter: document.lm2:95447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95447) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cd5f09e65b682db5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L95470)

  **Call shape [`ncmpi_mput_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L95470):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_short_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3507) · [LMX adapter: document.lm2:95447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95447) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ffafb57306d9ccbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_text`](../../docs/core_catalog/bindings/document.lm2#L90633)

  **Call shape [`ncmpi_mput_var_text`](../../docs/core_catalog/bindings/document.lm2#L90633):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_text(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3490) · [LMX adapter: document.lm2:90620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90620) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed513f3a1a9ddfc6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L90643)

  **Call shape [`ncmpi_mput_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L90643):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_text_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3492) · [LMX adapter: document.lm2:90620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90620) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a5df81223e49c69d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L95519)

  **Call shape [`ncmpi_mput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L95519):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uchar(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3500) · [LMX adapter: document.lm2:95505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95505) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_caefc7ebec2d866b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L95530)

  **Call shape [`ncmpi_mput_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L95530):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uchar_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3502) · [LMX adapter: document.lm2:95505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95505) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_67d3959dfe33c4f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L95579)

  **Call shape [`ncmpi_mput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L95579):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uint(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3521) · [LMX adapter: document.lm2:95565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95565) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dbe40954e08404f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L95590)

  **Call shape [`ncmpi_mput_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L95590):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uint_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3523) · [LMX adapter: document.lm2:95565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95565) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f4f9bf8f37cba5dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L95639)

  **Call shape [`ncmpi_mput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L95639):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ulonglong(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3546) · [LMX adapter: document.lm2:95625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95625) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3b194bb6756ac14e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L95650)

  **Call shape [`ncmpi_mput_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L95650):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ulonglong_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3549) · [LMX adapter: document.lm2:95625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95625) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a71314a91d1af58e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L95699)

  **Call shape [`ncmpi_mput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L95699):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ushort(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3510) · [LMX adapter: document.lm2:95685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95685) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c21d5057ee8891c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L95710)

  **Call shape [`ncmpi_mput_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L95710):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ushort_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3512) · [LMX adapter: document.lm2:95685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95685) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e2924ceb34ed2495).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara`](../../docs/core_catalog/bindings/document.lm2#L94180)

  **Call shape [`ncmpi_mput_vara`](../../docs/core_catalog/bindings/document.lm2#L94180):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara(input_ncid input_num input_varids input_starts input_counts input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3647) · [LMX adapter: document.lm2:94155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94155) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7b5734aaf96e4c8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_all`](../../docs/core_catalog/bindings/document.lm2#L94198)

  **Call shape [`ncmpi_mput_vara_all`](../../docs/core_catalog/bindings/document.lm2#L94198):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_all(input_ncid input_num input_varids input_starts input_counts input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3651) · [LMX adapter: document.lm2:94155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94155) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_be8571905251b77b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L92663)

  **Call shape [`ncmpi_mput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L92663):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_double(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3737) · [LMX adapter: document.lm2:92644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92644) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5ed373b6f62bd2d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L92677)

  **Call shape [`ncmpi_mput_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L92677):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_double_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3741) · [LMX adapter: document.lm2:92644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92644) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cc6f85240548d50e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L91612)

  **Call shape [`ncmpi_mput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L91612):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_float(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3728) · [LMX adapter: document.lm2:91593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91593) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_425357da1b815113).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L91626)

  **Call shape [`ncmpi_mput_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L91626):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_float_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3732) · [LMX adapter: document.lm2:91593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91593) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c97288c53a592b37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L92701)

  **Call shape [`ncmpi_mput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L92701):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_int(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3701) · [LMX adapter: document.lm2:92682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92682) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_022e27cad8f3e3a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L92715)

  **Call shape [`ncmpi_mput_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L92715):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_int_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3705) · [LMX adapter: document.lm2:92682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92682) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2922e1089722c0e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L94035)

  **Call shape [`ncmpi_mput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L94035):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_long(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3719) · [LMX adapter: document.lm2:94016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94016) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a96c78737da3d21c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L94049)

  **Call shape [`ncmpi_mput_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L94049):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_long_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3723) · [LMX adapter: document.lm2:94016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94016) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56a2e72f2fdf3519).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L91842)

  **Call shape [`ncmpi_mput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L91842):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_longlong(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3746) · [LMX adapter: document.lm2:91822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91822) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0a264825965e6993).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L91857)

  **Call shape [`ncmpi_mput_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L91857):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_longlong_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3750) · [LMX adapter: document.lm2:91822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91822) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8237a09ce5972cf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L92015)

  **Call shape [`ncmpi_mput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L92015):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_schar(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3665) · [LMX adapter: document.lm2:91995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91995) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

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

- [`document\netcdf\nc_put_var1`](../../docs/core_catalog/bindings/document.lm2#L75334)

  Write one value.

  **Call shape [`nc_put_var1`](../../docs/core_catalog/bindings/document.lm2#L75334):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1(input_ncid input_varid input_indexp input_op)
  ```

  <a id="worked-capi_0e65af8e3e8bb5d8"></a>
  **LMX example · `nc_put_var1`**

  Check whether `nc_put_var1` succeeded.

  ```lm2
  int: status := document\netcdf\netcdf\nc_put_var1(ncid varid indexp op)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarput.c:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-783)

  Source: [netcdf.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-904) · [LMX adapter: document.lm2:75321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75321) · [netcdf.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-906) · [LMX adapter: document.lm2:75321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75321)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0e65af8e3e8bb5d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L72977)

  **Call shape [`nc_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L72977):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_double(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-831)

  Source: [netcdf.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1330) · [LMX adapter: document.lm2:72965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72965) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_26c7b209d53cd3a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L72994)

  **Call shape [`nc_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L72994):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_float(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-825)

  Source: [netcdf.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1324) · [LMX adapter: document.lm2:72982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72982) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0f3fb3be19ae7fba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L73011)

  **Call shape [`nc_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L73011):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_int(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-813)

  Source: [netcdf.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1312) · [LMX adapter: document.lm2:72999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72999) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7a60a4a0c99ebb1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L73028)

  **Call shape [`nc_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L73028):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_long(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-819)

  Source: [netcdf.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1318) · [LMX adapter: document.lm2:73016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73016) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_79325b498fb649ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L73045)

  **Call shape [`nc_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L73045):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_longlong(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-855)

  Source: [netcdf.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1352) · [LMX adapter: document.lm2:73033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73033) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f36296f0dde88893).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L73062)

  **Call shape [`nc_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L73062):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_schar(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-795)

  Source: [netcdf.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1296) · [LMX adapter: document.lm2:73050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73050) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_72469a1f8411edef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L73079)

  **Call shape [`nc_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L73079):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_short(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-807)

  Source: [netcdf.h:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1304) · [LMX adapter: document.lm2:73067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73067) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9d02c41003ebfc26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_string`](../../docs/core_catalog/bindings/document.lm2#L72960)

  **Call shape [`nc_put_var1_string`](../../docs/core_catalog/bindings/document.lm2#L72960):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_string(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-867)

  Source: [netcdf.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1368) · [LMX adapter: document.lm2:72948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72948) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e498384723b9fabe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L72943)

  Begin {put,get}_var1

  **Call shape [`nc_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L72943):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_text(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-789)

  Source: [netcdf.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1279) · [LMX adapter: document.lm2:72930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72930) · [netcdf.h:1282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1282) · [LMX adapter: document.lm2:72930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72930)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7ef2193a767e418f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L75252)

  **Call shape [`nc_put_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L75252):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_ubyte(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-837)

  Source: [netcdf.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1909) · [LMX adapter: document.lm2:75239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75239) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ad25bf415c38d35c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L75262)

  **Call shape [`nc_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L75262):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_uchar(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-801)

  Source: [netcdf.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1288) · [LMX adapter: document.lm2:75239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75239) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c44ce604ae02b3f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L75280)

  **Call shape [`nc_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L75280):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_uint(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-849)

  Source: [netcdf.h:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1344) · [LMX adapter: document.lm2:75267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75267) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fd5505d3f5ae778d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75298)

  **Call shape [`nc_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75298):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_ulonglong(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-861)

  Source: [netcdf.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1360) · [LMX adapter: document.lm2:75285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75285) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_167dbf546830a2aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L75316)

  **Call shape [`nc_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L75316):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_ushort(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-843)

  Source: [netcdf.h:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1336) · [LMX adapter: document.lm2:75303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75303) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1be12ab7e20fbbab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_bput_var1`](../../docs/core_catalog/bindings/document.lm2#L84253)

  **Call shape [`ncmpi_bput_var1`](../../docs/core_catalog/bindings/document.lm2#L84253):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1(input_ncid input_varid input_start input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2437) · [LMX adapter: document.lm2:84232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84232) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_51a115799f68939a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L83607)

  **Call shape [`ncmpi_bput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L83607):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_double(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2461) · [LMX adapter: document.lm2:83592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83592) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_021cb39af5fb1ccb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L83664)

  **Call shape [`ncmpi_bput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L83664):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_float(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2457) · [LMX adapter: document.lm2:83649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83649) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fb684facb21d822c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L83721)

  **Call shape [`ncmpi_bput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L83721):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_int(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2453) · [LMX adapter: document.lm2:83706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83706) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d56dd4ed6e651ce1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L83778)

  **Call shape [`ncmpi_bput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L83778):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_long(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2524) · [LMX adapter: document.lm2:83763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83763) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8b225f0e9ba32de2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L83835)

  **Call shape [`ncmpi_bput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L83835):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_longlong(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2465) · [LMX adapter: document.lm2:83820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83820) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3ae284f816cd1391).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L83892)

  **Call shape [`ncmpi_bput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L83892):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_schar(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2445) · [LMX adapter: document.lm2:83877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83877) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1f1959a41ff1778c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L83949)

  **Call shape [`ncmpi_bput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L83949):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_short(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2449) · [LMX adapter: document.lm2:83934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83934) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d6a295b4e936b586).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L83550)

  **Call shape [`ncmpi_bput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L83550):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_text(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2441) · [LMX adapter: document.lm2:83535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83535) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4cbfe2c7b99d06fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L84007)

  **Call shape [`ncmpi_bput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L84007):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_uchar(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2512) · [LMX adapter: document.lm2:83992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83992) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ad74cf63ecd011c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L84065)

  **Call shape [`ncmpi_bput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L84065):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_uint(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2520) · [LMX adapter: document.lm2:84050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84050) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ab256124765df0a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84122)

  **Call shape [`ncmpi_bput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84122):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_ulonglong(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2528) · [LMX adapter: document.lm2:84107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84107) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_68b8994c75aad0b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L84179)

  **Call shape [`ncmpi_bput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L84179):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_ushort(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2516) · [LMX adapter: document.lm2:84164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84164) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d84ab7267d226bb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1`](../../docs/core_catalog/bindings/document.lm2#L84269)

  Begin {iput,iget,bput}_var1

  **Call shape [`ncmpi_iput_var1`](../../docs/core_catalog/bindings/document.lm2#L84269):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1(input_ncid input_varid input_start input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2369) · [LMX adapter: document.lm2:84232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84232) · [pnetcdf.h.in:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2372) · [LMX adapter: document.lm2:84232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84232)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4dbe572680b2dcd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L83618)

  **Call shape [`ncmpi_iput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L83618):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_double(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2397) · [LMX adapter: document.lm2:83592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83592) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_46de9dc137341655).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L83675)

  **Call shape [`ncmpi_iput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L83675):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_float(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2393) · [LMX adapter: document.lm2:83649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83649) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_049fc9ac1a690695).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L83732)

  **Call shape [`ncmpi_iput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L83732):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_int(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2389) · [LMX adapter: document.lm2:83706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83706) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9db224411a5cc374).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L83789)

  **Call shape [`ncmpi_iput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L83789):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_long(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2484) · [LMX adapter: document.lm2:83763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83763) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ff1779ab906bf0e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L83846)

  **Call shape [`ncmpi_iput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L83846):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_longlong(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2401) · [LMX adapter: document.lm2:83820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83820) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_437285a9aca35ebe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L83903)

  **Call shape [`ncmpi_iput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L83903):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_schar(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2381) · [LMX adapter: document.lm2:83877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83877) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c4f5f57d04c778f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L83960)

  **Call shape [`ncmpi_iput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L83960):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_short(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2385) · [LMX adapter: document.lm2:83934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83934) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_deaa57d098ca5c51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L83561)

  **Call shape [`ncmpi_iput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L83561):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_text(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2377) · [LMX adapter: document.lm2:83535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83535) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8870a47df253e8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L84019)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L84019):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_uchar(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2469) · [LMX adapter: document.lm2:83992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83992) · [pnetcdf.h.in:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2472) · [LMX adapter: document.lm2:83992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83992)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e055cbd3e81e8f16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L84076)

  **Call shape [`ncmpi_iput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L84076):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_uint(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2480) · [LMX adapter: document.lm2:84050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84050) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d1c69b60249d319f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84133)

  **Call shape [`ncmpi_iput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84133):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_ulonglong(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2488) · [LMX adapter: document.lm2:84107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84107) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3e214239e5956670).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L84190)

  **Call shape [`ncmpi_iput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L84190):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_ushort(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2476) · [LMX adapter: document.lm2:84164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84164) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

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

- [`document\netcdf\NC_RO_put_vara`](../../docs/core_catalog/bindings/document.lm2#L74927)

  **Call shape [`NC_RO_put_vara`](../../docs/core_catalog/bindings/document.lm2#L74927):**

  ```lm2
  document\netcdf\netcdf\NC_RO_put_vara(input_ncid input_varid input_start input_count input_value input_arg6)
  ```

  **C implementation:** [dreadonly.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-168)

  Source: [netcdf_dispatch.h.in:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-179) · [LMX adapter: document.lm2:74909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74909) · [dreadonly.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2a9b435e0f2014c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara`](../../docs/core_catalog/bindings/document.lm2#L74904)

  Write an array of values.

  **Call shape [`nc_put_vara`](../../docs/core_catalog/bindings/document.lm2#L74904):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara(input_ncid input_varid input_startp input_countp input_op)
  ```

  <a id="worked-capi_c839cd27849faf59"></a>
  **LMX example · `nc_put_vara`**

  Check whether `nc_put_vara` succeeded.

  ```lm2
  int: status := document\netcdf\netcdf\nc_put_vara(ncid varid startp countp op)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarput.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-633)

  Source: [netcdf.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-913) · [LMX adapter: document.lm2:74888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74888) · [netcdf.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-915) · [LMX adapter: document.lm2:74888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74888)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c839cd27849faf59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L73140)

  **Call shape [`nc_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L73140):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_double(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-702)

  Source: [netcdf.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1435) · [LMX adapter: document.lm2:73125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73125) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_db39e07f68c68dfa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L73160)

  **Call shape [`nc_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L73160):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_float(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-694)

  Source: [netcdf.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1427) · [LMX adapter: document.lm2:73145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73145) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2879f84372d9381a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L73180)

  **Call shape [`nc_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L73180):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_int(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-678)

  Source: [netcdf.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1411) · [LMX adapter: document.lm2:73165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73165) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_41e96f4e4d6a1f0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L73200)

  **Call shape [`nc_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L73200):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_long(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-686)

  Source: [netcdf.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1419) · [LMX adapter: document.lm2:73185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73185) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_37698ac5061b2777).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L73220)

  **Call shape [`nc_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L73220):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_longlong(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-734)

  Source: [netcdf.h:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1459) · [LMX adapter: document.lm2:73205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73205) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_bdcb7fab8a1299e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L74767)

  **Call shape [`nc_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L74767):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_schar(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-654)

  Source: [netcdf.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1395) · [LMX adapter: document.lm2:74752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74752) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_580e5594aefd24d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L74787)

  **Call shape [`nc_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L74787):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_short(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-670)

  Source: [netcdf.h:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1403) · [LMX adapter: document.lm2:74772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74772) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_04cf3ef355159d95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_string`](../../docs/core_catalog/bindings/document.lm2#L73120)

  **Call shape [`nc_put_vara_string`](../../docs/core_catalog/bindings/document.lm2#L73120):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_string(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-750)

  Source: [netcdf.h:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1475) · [LMX adapter: document.lm2:73105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73105) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_07f58ba0a17c0142).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L73100)

  Begin {put,get}_vara

  **Call shape [`nc_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L73100):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_text(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-646)

  Source: [netcdf.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1376) · [LMX adapter: document.lm2:73084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73084) · [netcdf.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1379) · [LMX adapter: document.lm2:73084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73084)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e759c4be5d2e7508).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74808)

  **Call shape [`nc_put_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74808):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_ubyte(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-710)

  Source: [netcdf.h:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1915) · [LMX adapter: document.lm2:74792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74792) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_63fc7bedf91e7e6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L74820)

  **Call shape [`nc_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L74820):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_uchar(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-662)

  Source: [netcdf.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1387) · [LMX adapter: document.lm2:74792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74792) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7456a781804fc3fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L74841)

  **Call shape [`nc_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L74841):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_uint(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-726)

  Source: [netcdf.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1451) · [LMX adapter: document.lm2:74825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74825) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e79a39c52e3c98a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74862)

  **Call shape [`nc_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74862):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_ulonglong(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-742)

  Source: [netcdf.h:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1467) · [LMX adapter: document.lm2:74846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74846) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_16f535464358e122).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L74883)

  **Call shape [`nc_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L74883):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_ushort(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-718)

  Source: [netcdf.h:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1443) · [LMX adapter: document.lm2:74867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74867) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3c567c40cf6750d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_bput_vara`](../../docs/core_catalog/bindings/document.lm2#L85212)

  **Call shape [`ncmpi_bput_vara`](../../docs/core_catalog/bindings/document.lm2#L85212):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara(input_ncid input_varid input_start input_count input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2735) · [LMX adapter: document.lm2:85188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85188) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ca7a8b9c1f8f829).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L84498)

  **Call shape [`ncmpi_bput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L84498):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_double(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2760) · [LMX adapter: document.lm2:84480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84480) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fe6178f3366f5f94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L84565)

  **Call shape [`ncmpi_bput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L84565):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_float(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2756) · [LMX adapter: document.lm2:84547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84547) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8e02ec5f3a07220).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L84632)

  **Call shape [`ncmpi_bput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L84632):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_int(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2752) · [LMX adapter: document.lm2:84614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84614) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f976fe3ceda9f68e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L84699)

  **Call shape [`ncmpi_bput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L84699):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_long(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2824) · [LMX adapter: document.lm2:84681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84681) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dccddb57c7b3892e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L84766)

  **Call shape [`ncmpi_bput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L84766):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_longlong(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2764) · [LMX adapter: document.lm2:84748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84748) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6c5340f1a4ecd6e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L84833)

  **Call shape [`ncmpi_bput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L84833):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_schar(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2740) · [LMX adapter: document.lm2:84815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84815) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_df6cffa322f78176).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L84900)

  **Call shape [`ncmpi_bput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L84900):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_short(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2748) · [LMX adapter: document.lm2:84882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84882) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a491cc9affebf042).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L84431)

  **Call shape [`ncmpi_bput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L84431):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_text(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2744) · [LMX adapter: document.lm2:84413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84413) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_17ec7d33e3de1475).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L84968)

  **Call shape [`ncmpi_bput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L84968):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_uchar(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2812) · [LMX adapter: document.lm2:84950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84950) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_37df0793dba63f20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L85036)

  **Call shape [`ncmpi_bput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L85036):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_uint(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2820) · [LMX adapter: document.lm2:85018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85018) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_01b4f6891d726aef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85103)

  **Call shape [`ncmpi_bput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85103):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_ulonglong(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2828) · [LMX adapter: document.lm2:85085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85085) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0e849d8fad15bba3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L85170)

  **Call shape [`ncmpi_bput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L85170):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_ushort(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2816) · [LMX adapter: document.lm2:85152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85152) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ca0c10b91cbb7220).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara`](../../docs/core_catalog/bindings/document.lm2#L85230)

  Begin {iput,iget,bput}_vara

  **Call shape [`ncmpi_iput_vara`](../../docs/core_catalog/bindings/document.lm2#L85230):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara(input_ncid input_varid input_start input_count input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2666) · [LMX adapter: document.lm2:85188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85188) · [pnetcdf.h.in:2669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2669) · [LMX adapter: document.lm2:85188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85188)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3bc5df134be2ac0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L84511)

  **Call shape [`ncmpi_iput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L84511):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_double(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2694) · [LMX adapter: document.lm2:84480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84480) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b520fc7cec1ecf09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L84578)

  **Call shape [`ncmpi_iput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L84578):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_float(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2690) · [LMX adapter: document.lm2:84547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84547) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5132b6c508d7674e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L84645)

  **Call shape [`ncmpi_iput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L84645):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_int(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2686) · [LMX adapter: document.lm2:84614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84614) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_73a38b82e2d74157).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L84712)

  **Call shape [`ncmpi_iput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L84712):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_long(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2783) · [LMX adapter: document.lm2:84681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84681) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0bab6108cb44c3cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L84779)

  **Call shape [`ncmpi_iput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L84779):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_longlong(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2698) · [LMX adapter: document.lm2:84748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84748) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fa47e0762a88dee0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L84846)

  **Call shape [`ncmpi_iput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L84846):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_schar(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2674) · [LMX adapter: document.lm2:84815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84815) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b4c773066ac9b997).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L84913)

  **Call shape [`ncmpi_iput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L84913):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_short(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2682) · [LMX adapter: document.lm2:84882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84882) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f5b5950f917fb5b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L84444)

  **Call shape [`ncmpi_iput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L84444):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_text(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2678) · [LMX adapter: document.lm2:84413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84413) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_397b04466ed8e9b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L84982)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L84982):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_uchar(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2768) · [LMX adapter: document.lm2:84950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84950) · [pnetcdf.h.in:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2771) · [LMX adapter: document.lm2:84950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84950)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a7fef58c33f7351b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L85049)

  **Call shape [`ncmpi_iput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L85049):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_uint(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2779) · [LMX adapter: document.lm2:85018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85018) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_00919b6beadb550c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85116)

  **Call shape [`ncmpi_iput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85116):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_ulonglong(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2787) · [LMX adapter: document.lm2:85085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85085) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4024064b9c7c710f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L85183)

  **Call shape [`ncmpi_iput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L85183):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_ushort(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2775) · [LMX adapter: document.lm2:85152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85152) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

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

- [`document\netcdf\nc_put_vars`](../../docs/core_catalog/bindings/document.lm2#L74343)

  Write slices of an array of values.

  **Call shape [`nc_put_vars`](../../docs/core_catalog/bindings/document.lm2#L74343):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  <a id="worked-capi_cbe044c35f1a5049"></a>
  **LMX example · `nc_put_vars`**

  Check whether `nc_put_vars` succeeded.

  ```lm2
  int: status := document\netcdf\netcdf\nc_put_vars(ncid varid startp countp stridep op)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarput.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1048)

  Source: [netcdf.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-923) · [LMX adapter: document.lm2:74324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74324) · [netcdf.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-925) · [LMX adapter: document.lm2:74324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74324)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cbe044c35f1a5049).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L74071)

  **Call shape [`nc_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L74071):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_double(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1124)

  Source: [netcdf.h:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1556) · [LMX adapter: document.lm2:74053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74053) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5d4cd1806a999c41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L74094)

  **Call shape [`nc_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L74094):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_float(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1114)

  Source: [netcdf.h:1546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1546) · [LMX adapter: document.lm2:74076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74076) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1679ba527cf90511).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L74117)

  **Call shape [`nc_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L74117):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_int(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1094)

  Source: [netcdf.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1526) · [LMX adapter: document.lm2:74099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74099) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5eed9b0e07b8eebc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L74140)

  **Call shape [`nc_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L74140):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_long(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1104)

  Source: [netcdf.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1536) · [LMX adapter: document.lm2:74122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74122) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_785bd341612e8110).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L74163)

  **Call shape [`nc_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L74163):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_longlong(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1164)

  Source: [netcdf.h:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1586) · [LMX adapter: document.lm2:74145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74145) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4a27ddb5070b4ab1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L74186)

  **Call shape [`nc_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L74186):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_schar(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1065)

  Source: [netcdf.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1506) · [LMX adapter: document.lm2:74168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74168) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_55a7138402b39aed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L74209)

  **Call shape [`nc_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L74209):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_short(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1084)

  Source: [netcdf.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1516) · [LMX adapter: document.lm2:74191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74191) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_37079110469ab295).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_string`](../../docs/core_catalog/bindings/document.lm2#L74048)

  **Call shape [`nc_put_vars_string`](../../docs/core_catalog/bindings/document.lm2#L74048):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_string(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1184)

  Source: [netcdf.h:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1606) · [LMX adapter: document.lm2:74030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74030) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ab2d03b39bb6276f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L74025)

  Begin {put,get}_vars

  **Call shape [`nc_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L74025):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_text(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1056)

  Source: [netcdf.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1483) · [LMX adapter: document.lm2:74006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74006) · [netcdf.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1486) · [LMX adapter: document.lm2:74006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74006)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e7f60fbf9747d967).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74233)

  **Call shape [`nc_put_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74233):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1134)

  Source: [netcdf.h:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1921) · [LMX adapter: document.lm2:74214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74214) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b4e6abba1cea451b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L74247)

  **Call shape [`nc_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L74247):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_uchar(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1074)

  Source: [netcdf.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1496) · [LMX adapter: document.lm2:74214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74214) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ab18b33c1b4f2f53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L74271)

  **Call shape [`nc_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L74271):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_uint(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1154)

  Source: [netcdf.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1576) · [LMX adapter: document.lm2:74252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74252) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_18b6ad228f421465).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74295)

  **Call shape [`nc_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74295):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1174)

  Source: [netcdf.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1596) · [LMX adapter: document.lm2:74276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74276) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7ade7ed717bf1a98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L74319)

  **Call shape [`nc_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L74319):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_ushort(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1144)

  Source: [netcdf.h:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1566) · [LMX adapter: document.lm2:74300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74300) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5a559ab4e30553f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_bput_vars`](../../docs/core_catalog/bindings/document.lm2#L85788)

  **Call shape [`ncmpi_bput_vars`](../../docs/core_catalog/bindings/document.lm2#L85788):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars(input_ncid input_varid input_start input_count input_stride input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2920) · [LMX adapter: document.lm2:85761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85761) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_81f4d009e1335d4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L85916)

  **Call shape [`ncmpi_bput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L85916):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_double(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2951) · [LMX adapter: document.lm2:85895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85895) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e0a6b3b81f3cf158).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L86282)

  **Call shape [`ncmpi_bput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L86282):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_float(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2946) · [LMX adapter: document.lm2:86261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86261) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_451e0d80a75544e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L88655)

  **Call shape [`ncmpi_bput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L88655):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_int(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2941) · [LMX adapter: document.lm2:88634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88634) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_16d128fa8fe051f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L86738)

  **Call shape [`ncmpi_bput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L86738):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_long(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:3029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3029) · [LMX adapter: document.lm2:86717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86717) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4cef4d903833badf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L85834)

  **Call shape [`ncmpi_bput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L85834):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_longlong(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2956) · [LMX adapter: document.lm2:85813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85813) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_476677ef96c78eae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L86849)

  **Call shape [`ncmpi_bput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L86849):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_schar(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2926) · [LMX adapter: document.lm2:86828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86828) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8122db79851d2a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L88856)

  **Call shape [`ncmpi_bput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L88856):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_short(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2936) · [LMX adapter: document.lm2:88835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88835) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fc61fc9766523df0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L87792)

  **Call shape [`ncmpi_bput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L87792):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_text(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2931) · [LMX adapter: document.lm2:87771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87771) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a98b1033c286c4b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L89108)

  **Call shape [`ncmpi_bput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L89108):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_uchar(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:3014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3014) · [LMX adapter: document.lm2:89087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89087) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b387de7ec3ba1427).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L87503)

  **Call shape [`ncmpi_bput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L87503):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_uint(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:3024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3024) · [LMX adapter: document.lm2:87482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87482) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7f181af7901640b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89263)

  **Call shape [`ncmpi_bput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89263):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_ulonglong(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:3034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3034) · [LMX adapter: document.lm2:89242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89242) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_683175096c5a5189).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L88459)

  **Call shape [`ncmpi_bput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L88459):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_ushort(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3019) · [LMX adapter: document.lm2:88438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88438) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_65baa80daaa3ce76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars`](../../docs/core_catalog/bindings/document.lm2#L85808)

  Begin {iput,iget,bput}_vars

  **Call shape [`ncmpi_iput_vars`](../../docs/core_catalog/bindings/document.lm2#L85808):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars(input_ncid input_varid input_start input_count input_stride input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2836) · [LMX adapter: document.lm2:85761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85761) · [pnetcdf.h.in:2839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2839) · [LMX adapter: document.lm2:85761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85761)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a89aa74bf22da588).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L85931)

  **Call shape [`ncmpi_iput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L85931):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_double(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2870) · [LMX adapter: document.lm2:85895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85895) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e4ad294d55bc9885).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L86297)

  **Call shape [`ncmpi_iput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L86297):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_float(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2865) · [LMX adapter: document.lm2:86261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86261) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3af78c316b400c0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L88670)

  **Call shape [`ncmpi_iput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L88670):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_int(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2860) · [LMX adapter: document.lm2:88634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88634) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3eb507d744c61b66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L86753)

  **Call shape [`ncmpi_iput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L86753):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_long(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2979) · [LMX adapter: document.lm2:86717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86717) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ec8219ce40f6e1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L85849)

  **Call shape [`ncmpi_iput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L85849):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_longlong(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2875) · [LMX adapter: document.lm2:85813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85813) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3c411446a6252c2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L86864)

  **Call shape [`ncmpi_iput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L86864):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_schar(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2845) · [LMX adapter: document.lm2:86828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86828) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c6bf903e4530f505).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L88871)

  **Call shape [`ncmpi_iput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L88871):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_short(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2855) · [LMX adapter: document.lm2:88835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88835) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6ac3e7c0dd5b8f00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L87807)

  **Call shape [`ncmpi_iput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L87807):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_text(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2850) · [LMX adapter: document.lm2:87771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87771) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_18f6036896c9a662).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L89124)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L89124):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_uchar(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2961) · [LMX adapter: document.lm2:89087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89087) · [pnetcdf.h.in:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2964) · [LMX adapter: document.lm2:89087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89087)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a18293b6f2a0599c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L87518)

  **Call shape [`ncmpi_iput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L87518):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_uint(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2974) · [LMX adapter: document.lm2:87482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87482) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f596b76f3fcf2ca0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89278)

  **Call shape [`ncmpi_iput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89278):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_ulonglong(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2984) · [LMX adapter: document.lm2:89242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89242) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4973bd3e57d0d5ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L88474)

  **Call shape [`ncmpi_iput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L88474):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_ushort(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2969) · [LMX adapter: document.lm2:88438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88438) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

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

- [`document\netcdf\NC_NOTNC3_put_varm`](../../docs/core_catalog/bindings/document.lm2#L73744)

  This function only does anything for netcdf-3 files.

  **Result:** ::NC_ENOTNC3 Not a netCDF classic format file.

  **Call shape [`NC_NOTNC3_put_varm`](../../docs/core_catalog/bindings/document.lm2#L73744):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC3_put_varm(input_ncid input_varid input_start input_edges input_stride input_imapp input_value0 input_memtype)
  ```

  <a id="worked-capi_e4bdd0f8ad60c9ba"></a>
  **LMX example · `NC_NOTNC3_put_varm`**

  Compare the result of `NC_NOTNC3_put_varm` with a reference value `expected` of the same type.

  ```lm2
  int: observed := document\netcdf\netcdf\NC_NOTNC3_put_varm(ncid varid start edges stride imapp value0 memtype)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [dnotnc3.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc3.c&lang=en#line-51)

  Source: [dnotnc3.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc3.c&lang=en#line-35) · [netcdf_dispatch.h.in:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-246) · [LMX adapter: document.lm2:73723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73723)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e4bdd0f8ad60c9ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm`](../../docs/core_catalog/bindings/document.lm2#L73355)

  Write mapped slices of an array of values.

  **Call shape [`nc_put_varm`](../../docs/core_catalog/bindings/document.lm2#L73355):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1243)

  Source: [netcdf.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-935) · [LMX adapter: document.lm2:73333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73333) · [netcdf.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-937) · [LMX adapter: document.lm2:73333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73333)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6d48329350e69b9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L73638)

  **Call shape [`nc_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L73638):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_double(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1320)

  Source: [netcdf.h:1689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1689) · [LMX adapter: document.lm2:73617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73617) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1427550fef33cabf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L73489)

  **Call shape [`nc_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L73489):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_float(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1310)

  Source: [netcdf.h:1679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1679) · [LMX adapter: document.lm2:73468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73468) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_524bf85180a8e6d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L73569)

  **Call shape [`nc_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L73569):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_int(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1290)

  Source: [netcdf.h:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1659) · [LMX adapter: document.lm2:73548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73548) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_60016076b4bbc8a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L73824)

  **Call shape [`nc_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L73824):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_long(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1300)

  Source: [netcdf.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1669) · [LMX adapter: document.lm2:73803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73803) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ffb52f692b54d4e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L73718)

  **Call shape [`nc_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L73718):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_longlong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1360)

  Source: [netcdf.h:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1719) · [LMX adapter: document.lm2:73697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73697) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_58d8832afaedb96f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L73904)

  **Call shape [`nc_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L73904):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_schar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1260)

  Source: [netcdf.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1639) · [LMX adapter: document.lm2:73883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73883) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_175f4b593dea77ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L74369)

  **Call shape [`nc_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L74369):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_short(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1280)

  Source: [netcdf.h:1649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1649) · [LMX adapter: document.lm2:74348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74348) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_31ae203d94245f99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_string`](../../docs/core_catalog/bindings/document.lm2#L73246)

  **Call shape [`nc_put_varm_string`](../../docs/core_catalog/bindings/document.lm2#L73246):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_string(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1380)

  Source: [netcdf.h:1739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1739) · [LMX adapter: document.lm2:73225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73225) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e6e62221957414c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L73851)

  Begin {put,get}_varm

  **Call shape [`nc_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L73851):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_text(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1251)

  Source: [netcdf.h:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1616) · [LMX adapter: document.lm2:73829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73829) · [netcdf.h:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1619) · [LMX adapter: document.lm2:73829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73829)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_54c7354e2366437e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73931)

  **Call shape [`nc_put_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73931):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1330)

  Source: [netcdf.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1929) · [LMX adapter: document.lm2:73909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73909) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_85a7c08085c194a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L73947)

  **Call shape [`nc_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L73947):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_uchar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1270)

  Source: [netcdf.h:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1629) · [LMX adapter: document.lm2:73909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73909) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f84c178b3dcc7273).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L73436)

  **Call shape [`nc_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L73436):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_uint(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1350)

  Source: [netcdf.h:1709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1709) · [LMX adapter: document.lm2:73414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73414) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4561601d1b3a8a95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73665)

  **Call shape [`nc_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73665):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1370)

  Source: [netcdf.h:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1729) · [LMX adapter: document.lm2:73643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73643) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_260a51b0ca474002).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L73516)

  **Call shape [`nc_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L73516):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_ushort(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1340)

  Source: [netcdf.h:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1699) · [LMX adapter: document.lm2:73494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73494) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9e1dcccbf8c75443).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_bput_varm`](../../docs/core_catalog/bindings/document.lm2#L87033)

  **Call shape [`ncmpi_bput_varm`](../../docs/core_catalog/bindings/document.lm2#L87033):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm(input_ncid input_varid input_start input_count input_stride input_imap input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:3128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3128) · [LMX adapter: document.lm2:87003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87003) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_72120e885fe2f110).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L86613)

  **Call shape [`ncmpi_bput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L86613):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3159) · [LMX adapter: document.lm2:86589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86589) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e74429780c8db077).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L86659)

  **Call shape [`ncmpi_bput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L86659):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3154) · [LMX adapter: document.lm2:86635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86635) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_88e121230bbf6071).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L86490)

  **Call shape [`ncmpi_bput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L86490):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3149) · [LMX adapter: document.lm2:86466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86466) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0e5b706cecaad9e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L88390)

  **Call shape [`ncmpi_bput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L88390):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3241) · [LMX adapter: document.lm2:88366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88366) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_173d0afbc482baf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L85960)

  **Call shape [`ncmpi_bput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L85960):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3164) · [LMX adapter: document.lm2:85936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85936) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_59bbd7fb05a342c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L87836)

  **Call shape [`ncmpi_bput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L87836):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3134) · [LMX adapter: document.lm2:87812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87812) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3eee8af9099d1860).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86403)

  **Call shape [`ncmpi_bput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86403):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3144) · [LMX adapter: document.lm2:86379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86379) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dd50f35baa9e1186).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L88699)

  **Call shape [`ncmpi_bput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L88699):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3139) · [LMX adapter: document.lm2:88675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88675) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7851fe71417a62a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L88812)

  **Call shape [`ncmpi_bput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L88812):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3223) · [LMX adapter: document.lm2:88788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88788) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8b42c7e6b0b1067).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L88013)

  **Call shape [`ncmpi_bput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L88013):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3235) · [LMX adapter: document.lm2:87989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87989) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_75779c0b5b87360c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89307)

  **Call shape [`ncmpi_bput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89307):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3246) · [LMX adapter: document.lm2:89283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89283) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7e392ba4b673010f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L88121)

  **Call shape [`ncmpi_bput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L88121):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3229) · [LMX adapter: document.lm2:88097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88097) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6592220b351ccedc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm`](../../docs/core_catalog/bindings/document.lm2#L87055)

  Begin {iput,iget,bput}_varm

  **Call shape [`ncmpi_iput_varm`](../../docs/core_catalog/bindings/document.lm2#L87055):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm(input_ncid input_varid input_start input_count input_stride input_imap input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3042) · [LMX adapter: document.lm2:87003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87003) · [pnetcdf.h.in:3045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3045) · [LMX adapter: document.lm2:87003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87003)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f14d13823e960fcb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L86630)

  **Call shape [`ncmpi_iput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L86630):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3077) · [LMX adapter: document.lm2:86589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86589) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9062faf86811986e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L86676)

  **Call shape [`ncmpi_iput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L86676):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3072) · [LMX adapter: document.lm2:86635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86635) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9972d62d98659cef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L86507)

  **Call shape [`ncmpi_iput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L86507):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3067) · [LMX adapter: document.lm2:86466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86466) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c173c77e4fa37f3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L88407)

  **Call shape [`ncmpi_iput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L88407):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3187) · [LMX adapter: document.lm2:88366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88366) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_99df27f8d3f2b2fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L85977)

  **Call shape [`ncmpi_iput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L85977):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3082) · [LMX adapter: document.lm2:85936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85936) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8765d449d0a3e12f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L87853)

  **Call shape [`ncmpi_iput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L87853):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3051) · [LMX adapter: document.lm2:87812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87812) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_399ef0ea3e97df79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86420)

  **Call shape [`ncmpi_iput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86420):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3062) · [LMX adapter: document.lm2:86379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86379) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a18d414551dfa268).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L88716)

  **Call shape [`ncmpi_iput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L88716):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3057) · [LMX adapter: document.lm2:88675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88675) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c205a40b29f96c2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L88830)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L88830):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3169) · [LMX adapter: document.lm2:88788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88788) · [pnetcdf.h.in:3172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3172) · [LMX adapter: document.lm2:88788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88788)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_39a0f3a42032abbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L88030)

  **Call shape [`ncmpi_iput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L88030):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3182) · [LMX adapter: document.lm2:87989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87989) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_835ecadd2c6d0555).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89324)

  **Call shape [`ncmpi_iput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89324):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3192) · [LMX adapter: document.lm2:89283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89283) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_01f5f9975ae81e52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L88138)

  **Call shape [`ncmpi_iput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L88138):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3177) · [LMX adapter: document.lm2:88097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88097) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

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

- [`document\netcdf\nc_put_var`](../../docs/core_catalog/bindings/document.lm2#L75680)

  Write entire var of any type.

  **Call shape [`nc_put_var`](../../docs/core_catalog/bindings/document.lm2#L75680):**

  ```lm2
  document\netcdf\netcdf\nc_put_var(input_ncid input_varid input_op)
  ```

  <a id="worked-capi_fbb74916c051a8c7"></a>
  **LMX example · `nc_put_var`**

  Check whether `nc_put_var` succeeded.

  ```lm2
  int: status := document\netcdf\netcdf\nc_put_var(ncid varid op)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarput.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-922)

  Source: [netcdf.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-896) · [LMX adapter: document.lm2:75670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75670) · [netcdf.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-898) · [LMX adapter: document.lm2:75670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75670)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fbb74916c051a8c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L72681)

  **Call shape [`nc_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L72681):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_double(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-970)

  Source: [netcdf.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1794) · [LMX adapter: document.lm2:72672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72672) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1242e5a89d5a12ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L72695)

  **Call shape [`nc_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L72695):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_float(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-964)

  Source: [netcdf.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1788) · [LMX adapter: document.lm2:72686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72686) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c0b6619bd583fc5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L72709)

  **Call shape [`nc_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L72709):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_int(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-952)

  Source: [netcdf.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1776) · [LMX adapter: document.lm2:72700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72700) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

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
          int: file
          int: dimension
          int: variable
          [3]int: input := [5, 10, 15]
          [3]int: output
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

- [`document\netcdf\nc_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L72723)

  **Call shape [`nc_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L72723):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_long(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-958)

  Source: [netcdf.h:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1782) · [LMX adapter: document.lm2:72714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72714) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ecc50dd14c949114).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L72897)

  **Call shape [`nc_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L72897):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_longlong(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-994)

  Source: [netcdf.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1812) · [LMX adapter: document.lm2:72888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72888) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7006effbc3cf1be1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L72911)

  **Call shape [`nc_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L72911):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_schar(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-934)

  Source: [netcdf.h:1764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1764) · [LMX adapter: document.lm2:72902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72902) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_475a97cb4a6fdeaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L72925)

  **Call shape [`nc_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L72925):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_short(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-946)

  Source: [netcdf.h:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1770) · [LMX adapter: document.lm2:72916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72916) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ac76c64d3b9296dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_string`](../../docs/core_catalog/bindings/document.lm2#L72223)

  **Call shape [`nc_put_var_string`](../../docs/core_catalog/bindings/document.lm2#L72223):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_string(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1006)

  Source: [netcdf.h:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1824) · [LMX adapter: document.lm2:72214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72214) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f740ee1176140d21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L71799)

  Begin {put,get}_var

  **Call shape [`nc_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L71799):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_text(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-928)

  Source: [netcdf.h:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1749) · [LMX adapter: document.lm2:71789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71789) · [netcdf.h:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1752) · [LMX adapter: document.lm2:71789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71789)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5890863367ed3b36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L75612)

  **Call shape [`nc_put_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L75612):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_ubyte(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-976)

  Source: [netcdf.h:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1937) · [LMX adapter: document.lm2:75602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75602) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c8b8bccd2667545f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L75620)

  **Call shape [`nc_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L75620):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_uchar(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-940)

  Source: [netcdf.h:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1758) · [LMX adapter: document.lm2:75602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75602) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_35f6559489961d68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L75635)

  **Call shape [`nc_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L75635):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_uint(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-988)

  Source: [netcdf.h:1806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1806) · [LMX adapter: document.lm2:75625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75625) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_090f058fefb61fd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75650)

  **Call shape [`nc_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75650):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_ulonglong(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1000)

  Source: [netcdf.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1818) · [LMX adapter: document.lm2:75640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75640) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ec372efccb0ca21b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L75665)

  **Call shape [`nc_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L75665):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_ushort(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-982)

  Source: [netcdf.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1800) · [LMX adapter: document.lm2:75655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75655) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b4c06a52b498625a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_bput_var`](../../docs/core_catalog/bindings/document.lm2#L81454)

  **Call shape [`ncmpi_bput_var`](../../docs/core_catalog/bindings/document.lm2#L81454):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var(input_ncid input_varid input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2588) · [LMX adapter: document.lm2:81436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81436) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_119393e41b132389).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_double`](../../docs/core_catalog/bindings/document.lm2#L80918)

  **Call shape [`ncmpi_bput_var_double`](../../docs/core_catalog/bindings/document.lm2#L80918):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_double(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2607) · [LMX adapter: document.lm2:80906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80906) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_91cea71f013a7f1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_float`](../../docs/core_catalog/bindings/document.lm2#L80965)

  **Call shape [`ncmpi_bput_var_float`](../../docs/core_catalog/bindings/document.lm2#L80965):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_float(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2604) · [LMX adapter: document.lm2:80953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80953) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_03b2b3e1f3a652df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_int`](../../docs/core_catalog/bindings/document.lm2#L81012)

  **Call shape [`ncmpi_bput_var_int`](../../docs/core_catalog/bindings/document.lm2#L81012):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_int(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2601) · [LMX adapter: document.lm2:81000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81000) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_486d7629e115fda4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_long`](../../docs/core_catalog/bindings/document.lm2#L81059)

  **Call shape [`ncmpi_bput_var_long`](../../docs/core_catalog/bindings/document.lm2#L81059):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_long(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2656) · [LMX adapter: document.lm2:81047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81047) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8b494e186d074360).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L81106)

  **Call shape [`ncmpi_bput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L81106):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_longlong(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2610) · [LMX adapter: document.lm2:81094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81094) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ee1d71415845e46f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L81153)

  **Call shape [`ncmpi_bput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L81153):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_schar(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2592) · [LMX adapter: document.lm2:81141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81141) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1b2d85e0ddadba8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_short`](../../docs/core_catalog/bindings/document.lm2#L81200)

  **Call shape [`ncmpi_bput_var_short`](../../docs/core_catalog/bindings/document.lm2#L81200):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_short(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2598) · [LMX adapter: document.lm2:81188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81188) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e2c480355caab966).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_text`](../../docs/core_catalog/bindings/document.lm2#L80700)

  **Call shape [`ncmpi_bput_var_text`](../../docs/core_catalog/bindings/document.lm2#L80700):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_text(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2595) · [LMX adapter: document.lm2:80688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80688) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c91eb8128f270e18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L81248)

  **Call shape [`ncmpi_bput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L81248):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_uchar(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2647) · [LMX adapter: document.lm2:81236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81236) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8bc6dd4599f6d08f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L81296)

  **Call shape [`ncmpi_bput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L81296):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_uint(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2653) · [LMX adapter: document.lm2:81284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81284) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_156ce377c7ef96b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81343)

  **Call shape [`ncmpi_bput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81343):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_ulonglong(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2659) · [LMX adapter: document.lm2:81331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81331) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_068e1f47e78e88d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L81390)

  **Call shape [`ncmpi_bput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L81390):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_ushort(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2650) · [LMX adapter: document.lm2:81378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81378) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f9b6efe21676cbb8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var`](../../docs/core_catalog/bindings/document.lm2#L81468)

  Begin {iput,iget,bput}_var

  **Call shape [`ncmpi_iput_var`](../../docs/core_catalog/bindings/document.lm2#L81468):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var(input_ncid input_varid input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2535) · [LMX adapter: document.lm2:81436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81436) · [pnetcdf.h.in:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2538) · [LMX adapter: document.lm2:81436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81436)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_671ea1884b223e23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_double`](../../docs/core_catalog/bindings/document.lm2#L80927)

  **Call shape [`ncmpi_iput_var_double`](../../docs/core_catalog/bindings/document.lm2#L80927):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_double(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2557) · [LMX adapter: document.lm2:80906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80906) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f369ffe235fede07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_float`](../../docs/core_catalog/bindings/document.lm2#L80974)

  **Call shape [`ncmpi_iput_var_float`](../../docs/core_catalog/bindings/document.lm2#L80974):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_float(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2554) · [LMX adapter: document.lm2:80953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80953) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_823241a51487afa0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_int`](../../docs/core_catalog/bindings/document.lm2#L81021)

  **Call shape [`ncmpi_iput_var_int`](../../docs/core_catalog/bindings/document.lm2#L81021):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_int(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2551) · [LMX adapter: document.lm2:81000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81000) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7c4ec33667aa187c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_long`](../../docs/core_catalog/bindings/document.lm2#L81068)

  **Call shape [`ncmpi_iput_var_long`](../../docs/core_catalog/bindings/document.lm2#L81068):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_long(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2625) · [LMX adapter: document.lm2:81047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81047) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c7955a768e811bdd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L81115)

  **Call shape [`ncmpi_iput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L81115):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_longlong(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2560) · [LMX adapter: document.lm2:81094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81094) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a8a8f18297a3e663).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L81162)

  **Call shape [`ncmpi_iput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L81162):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_schar(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2542) · [LMX adapter: document.lm2:81141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81141) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_062f1b9166e9cbe8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_short`](../../docs/core_catalog/bindings/document.lm2#L81209)

  **Call shape [`ncmpi_iput_var_short`](../../docs/core_catalog/bindings/document.lm2#L81209):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_short(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2548) · [LMX adapter: document.lm2:81188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81188) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_44d787fad23388c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_text`](../../docs/core_catalog/bindings/document.lm2#L80709)

  **Call shape [`ncmpi_iput_var_text`](../../docs/core_catalog/bindings/document.lm2#L80709):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_text(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2545) · [LMX adapter: document.lm2:80688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80688) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e6c4c4bd3f75de9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L81258)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L81258):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_uchar(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2613) · [LMX adapter: document.lm2:81236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81236) · [pnetcdf.h.in:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2616) · [LMX adapter: document.lm2:81236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81236)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b7eb930cd1242750).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L81305)

  **Call shape [`ncmpi_iput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L81305):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_uint(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2622) · [LMX adapter: document.lm2:81284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81284) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_58a94560a5967373).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81352)

  **Call shape [`ncmpi_iput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81352):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_ulonglong(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2628) · [LMX adapter: document.lm2:81331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81331) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2cd2ded52ea533ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L81399)

  **Call shape [`ncmpi_iput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L81399):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_ushort(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2619) · [LMX adapter: document.lm2:81378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81378) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b0e8425cb102d0ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Variable-length data, caches and format interfaces

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `typeid1` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `vlen_element`, `len`, `data`, `typeid1` | A variable-length value, its element count and data. get_vlen_element reads its contents; put_vlen_element constructs a value of the given type. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | In NC_NOTNC4_get/put_vlen_element signatures, arg1–5 corresponds to ncid, typeid1, vlen_element, len and data. Get takes len as result storage; put takes it as an element count. |

- [`document\netcdf\NC_NOTNC4_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L75908)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not a netCDF-4 file.

  **Call shape [`NC_NOTNC4_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L75908):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_put_vlen_element(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [dnotnc4.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-417)

  Source: [dnotnc4.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-404) · [netcdf_dispatch.h.in:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-207) · [LMX adapter: document.lm2:75893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75893)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_75c2c788e1ed3430).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L75929)

  Put or get one element in a vlen array.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_EPERM Attempt to write to a read-only file.

  **Call shape [`nc_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L75929):**

  ```lm2
  document\netcdf\netcdf\nc_put_vlen_element(input_ncid input_typeid1 input_vlen_element input_len input_data)
  ```

  <a id="worked-capi_d846a8435725ec33"></a>
  **LMX example · `nc_put_vlen_element`**

  Check whether `nc_put_vlen_element` succeeded.

  ```lm2
  int: status := document\netcdf\netcdf\nc_put_vlen_element(ncid typeid1 vlen_element len data)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvlen.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-150)

  Source: [dvlen.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-130) · [netcdf.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-829) · [LMX adapter: document.lm2:75912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75912)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d846a8435725ec33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
