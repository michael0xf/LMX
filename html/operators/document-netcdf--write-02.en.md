# Writing variables — 2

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
| `starts`, `counts`, `num`, `varids` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `strides`, `imaps` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcount`, `bufcounts`, `buftype`, `datatypes`, `filetype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document\netcdf\ncmpi_mput_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L92030)

  **Call shape [`ncmpi_mput_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L92030):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_schar_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3669) · [LMX adapter: document.lm2:91995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91995) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a9f29e00998a6370).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L93099)

  **Call shape [`ncmpi_mput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L93099):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_short(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3683) · [LMX adapter: document.lm2:93080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93080) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8a4d4d3bfb04c022).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L93113)

  **Call shape [`ncmpi_mput_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L93113):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_short_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3687) · [LMX adapter: document.lm2:93080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93080) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_87ef3e2b8a369ff9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L92739)

  **Call shape [`ncmpi_mput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L92739):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_text(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3656) · [LMX adapter: document.lm2:92720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92720) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_19538546620be8c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L92753)

  **Call shape [`ncmpi_mput_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L92753):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_text_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3660) · [LMX adapter: document.lm2:92720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92720) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3983b3e718ed4cf0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L93996)

  **Call shape [`ncmpi_mput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L93996):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_uchar(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3674) · [LMX adapter: document.lm2:93976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93976) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f08472c2514a660a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L94011)

  **Call shape [`ncmpi_mput_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L94011):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_uchar_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3678) · [LMX adapter: document.lm2:93976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93976) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f322a7b70e6533c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L94309)

  **Call shape [`ncmpi_mput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L94309):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_uint(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3710) · [LMX adapter: document.lm2:94289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94289) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d44e339abbaf59dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L94324)

  **Call shape [`ncmpi_mput_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L94324):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_uint_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3714) · [LMX adapter: document.lm2:94289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94289) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f6da2c3f0d3b47cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L94542)

  **Call shape [`ncmpi_mput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L94542):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_ulonglong(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3755) · [LMX adapter: document.lm2:94522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94522) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_868c60c9f080d45f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L94557)

  **Call shape [`ncmpi_mput_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L94557):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_ulonglong_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3759) · [LMX adapter: document.lm2:94522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94522) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56987289d30c062d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L92234)

  **Call shape [`ncmpi_mput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L92234):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_ushort(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3692) · [LMX adapter: document.lm2:92214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92214) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_eaf432d41d40a8d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L92249)

  **Call shape [`ncmpi_mput_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L92249):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_ushort_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3696) · [LMX adapter: document.lm2:92214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92214) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fd07001a179628c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm`](../../docs/core_catalog/bindings/document.lm2#L91795)

  **Call shape [`ncmpi_mput_varm`](../../docs/core_catalog/bindings/document.lm2#L91795):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3885) · [LMX adapter: document.lm2:91764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91764) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9776b27cd16c31e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_all`](../../docs/core_catalog/bindings/document.lm2#L91817)

  **Call shape [`ncmpi_mput_varm_all`](../../docs/core_catalog/bindings/document.lm2#L91817):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3890) · [LMX adapter: document.lm2:91764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91764) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a5b8e40ecf3bc565).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L93143)

  **Call shape [`ncmpi_mput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L93143):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_double(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3995) · [LMX adapter: document.lm2:93118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93118) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_587f1c68994c8b56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L93161)

  **Call shape [`ncmpi_mput_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L93161):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_double_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:4000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4000) · [LMX adapter: document.lm2:93118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93118) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ab7e8e10fff2a44e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L92060)

  **Call shape [`ncmpi_mput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L92060):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_float(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3984) · [LMX adapter: document.lm2:92035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92035) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_70f72e76165d263d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L92078)

  **Call shape [`ncmpi_mput_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L92078):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_float_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3989) · [LMX adapter: document.lm2:92035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92035) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f331564bf118b6f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L91696)

  **Call shape [`ncmpi_mput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L91696):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_int(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3951) · [LMX adapter: document.lm2:91671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91671) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_31351b4ec5cacdf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L91714)

  **Call shape [`ncmpi_mput_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L91714):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_int_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3956) · [LMX adapter: document.lm2:91671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91671) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_358702da1ca0531e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L92191)

  **Call shape [`ncmpi_mput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L92191):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_long(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3973) · [LMX adapter: document.lm2:92166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92166) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_92f71bf46f0c3997).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L92209)

  **Call shape [`ncmpi_mput_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L92209):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_long_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3978) · [LMX adapter: document.lm2:92166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92166) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_292ba7dae49091fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L91418)

  **Call shape [`ncmpi_mput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L91418):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_longlong(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:4006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4006) · [LMX adapter: document.lm2:91392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91392) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cadef1f543f19733).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L91437)

  **Call shape [`ncmpi_mput_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L91437):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_longlong_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:4011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4011) · [LMX adapter: document.lm2:91392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91392) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09b3663767c592a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L93056)

  **Call shape [`ncmpi_mput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L93056):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_schar(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3907) · [LMX adapter: document.lm2:93030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93030) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed5682781b2743a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93075)

  **Call shape [`ncmpi_mput_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93075):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_schar_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3912) · [LMX adapter: document.lm2:93030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93030) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_45f1a647284f3227).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L94710)

  **Call shape [`ncmpi_mput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L94710):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_short(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3929) · [LMX adapter: document.lm2:94685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94685) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dbce94d4de85956d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L94728)

  **Call shape [`ncmpi_mput_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L94728):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_short_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3934) · [LMX adapter: document.lm2:94685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94685) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2cb8b0f6405d7a14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L93325)

  **Call shape [`ncmpi_mput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L93325):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_text(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3896) · [LMX adapter: document.lm2:93300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93300) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8330438a82e7e5ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L93343)

  **Call shape [`ncmpi_mput_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L93343):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_text_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3901) · [LMX adapter: document.lm2:93300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93300) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_17aff97e5c1a605a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L91926)

  **Call shape [`ncmpi_mput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L91926):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_uchar(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3918) · [LMX adapter: document.lm2:91900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91900) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d3e45d0ea56a4232).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L91945)

  **Call shape [`ncmpi_mput_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L91945):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_uchar_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3923) · [LMX adapter: document.lm2:91900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91900) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c08c1e016f1a9a85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L94498)

  **Call shape [`ncmpi_mput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L94498):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_uint(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3962) · [LMX adapter: document.lm2:94472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94472) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_43752c4bc8082a11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L94517)

  **Call shape [`ncmpi_mput_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L94517):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_uint_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3967) · [LMX adapter: document.lm2:94472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94472) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c25f4decb6929929).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L94355)

  **Call shape [`ncmpi_mput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L94355):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_ulonglong(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:4017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4017) · [LMX adapter: document.lm2:94329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94329) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09f797d6874d3832).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L94374)

  **Call shape [`ncmpi_mput_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L94374):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_ulonglong_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:4022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4022) · [LMX adapter: document.lm2:94329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94329) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c2410401d930b053).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L93498)

  **Call shape [`ncmpi_mput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L93498):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_ushort(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3940) · [LMX adapter: document.lm2:93472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93472) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c86ce603c5d95800).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93517)

  **Call shape [`ncmpi_mput_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93517):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_ushort_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3945) · [LMX adapter: document.lm2:93472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93472) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_27ae78f163a70846).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars`](../../docs/core_catalog/bindings/document.lm2#L94130)

  **Call shape [`ncmpi_mput_vars`](../../docs/core_catalog/bindings/document.lm2#L94130):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars(input_ncid input_num input_varids input_starts input_counts input_strides input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3765) · [LMX adapter: document.lm2:94102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94102) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9b7764d0ada3eb64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_all`](../../docs/core_catalog/bindings/document.lm2#L94150)

  **Call shape [`ncmpi_mput_vars_all`](../../docs/core_catalog/bindings/document.lm2#L94150):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3771) · [LMX adapter: document.lm2:94102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94102) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_af2addd42afa179c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L94755)

  **Call shape [`ncmpi_mput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L94755):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_double(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3858) · [LMX adapter: document.lm2:94733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94733) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4cd24007d7bf5dc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L94771)

  **Call shape [`ncmpi_mput_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L94771):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_double_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3862) · [LMX adapter: document.lm2:94733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94733) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_95cb5167ccdd46e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L92575)

  **Call shape [`ncmpi_mput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L92575):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_float(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3849) · [LMX adapter: document.lm2:92553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92553) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_19c5ba812b079e6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L92591)

  **Call shape [`ncmpi_mput_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L92591):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_float_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3853) · [LMX adapter: document.lm2:92553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92553) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a38b787ee64cc5b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L94268)

  **Call shape [`ncmpi_mput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L94268):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_int(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3822) · [LMX adapter: document.lm2:94246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94246) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2c0719d38c8028a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L94284)

  **Call shape [`ncmpi_mput_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L94284):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_int_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3826) · [LMX adapter: document.lm2:94246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94246) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f85dea11038e4217).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L93188)

  **Call shape [`ncmpi_mput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L93188):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_long(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3840) · [LMX adapter: document.lm2:93166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93166) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9cc7bc0c66bdb5ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L93204)

  **Call shape [`ncmpi_mput_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L93204):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_long_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3844) · [LMX adapter: document.lm2:93166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93166) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5a86543c8689b44b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L92106)

  **Call shape [`ncmpi_mput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L92106):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_longlong(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3867) · [LMX adapter: document.lm2:92083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92083) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cffa930754e6a332).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L92123)

  **Call shape [`ncmpi_mput_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L92123):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_longlong_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3871) · [LMX adapter: document.lm2:92083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92083) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_418ae03700381967).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L93904)

  **Call shape [`ncmpi_mput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L93904):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_schar(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3786) · [LMX adapter: document.lm2:93881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93881) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ba73169ecc01f423).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93921)

  **Call shape [`ncmpi_mput_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93921):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_schar_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3790) · [LMX adapter: document.lm2:93881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93881) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_68bc454c86f02620).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L94225)

  **Call shape [`ncmpi_mput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L94225):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_short(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3804) · [LMX adapter: document.lm2:94203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94203) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3519fa475cfe0c6f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L94241)

  **Call shape [`ncmpi_mput_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L94241):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_short_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3808) · [LMX adapter: document.lm2:94203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94203) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3578d0e6c7282b8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L93370)

  **Call shape [`ncmpi_mput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L93370):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_text(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3777) · [LMX adapter: document.lm2:93348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93348) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7fc70d347c6bbebc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L93386)

  **Call shape [`ncmpi_mput_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L93386):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_text_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3781) · [LMX adapter: document.lm2:93348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93348) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8605cc9708cbf303).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L92395)

  **Call shape [`ncmpi_mput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L92395):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_uchar(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3795) · [LMX adapter: document.lm2:92372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92372) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_67a527eea274b9fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L92412)

  **Call shape [`ncmpi_mput_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L92412):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_uchar_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3799) · [LMX adapter: document.lm2:92372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92372) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0abe896effbec7f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L93678)

  **Call shape [`ncmpi_mput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L93678):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_uint(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3831) · [LMX adapter: document.lm2:93655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93655) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3a040acdb38d3452).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L93695)

  **Call shape [`ncmpi_mput_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L93695):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_uint_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3835) · [LMX adapter: document.lm2:93655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93655) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2d2c8a9c4639eb7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93811)

  **Call shape [`ncmpi_mput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93811):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_ulonglong(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3876) · [LMX adapter: document.lm2:93788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93788) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dd6e120bbe6f0709).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L93828)

  **Call shape [`ncmpi_mput_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L93828):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_ulonglong_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3880) · [LMX adapter: document.lm2:93788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93788) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2042b0d727453771).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L91742)

  **Call shape [`ncmpi_mput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L91742):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_ushort(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3813) · [LMX adapter: document.lm2:91719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91719) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_563b7c7999f60279).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L91759)

  **Call shape [`ncmpi_mput_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L91759):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_ushort_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3817) · [LMX adapter: document.lm2:91719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91719) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2f128ad8c80dd876).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vard`](../../docs/core_catalog/bindings/document.lm2#L80144)

  **Call shape [`ncmpi_put_vard`](../../docs/core_catalog/bindings/document.lm2#L80144):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vard(input_ncid input_varid input_filetype input_ip input_bufcount input_buftype)
  ```

  <a id="worked-capi_09266ce868242a0a"></a>
  **LMX example · `ncmpi_put_vard`**

  Check whether `ncmpi_put_vard` succeeded.

  ```lm2
  int: status := document\netcdf\pnetcdf\ncmpi_put_vard(ncid varid filetype ip bufcount buftype)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2333) · [LMX adapter: document.lm2:80126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80126) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09266ce868242a0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vard_all`](../../docs/core_catalog/bindings/document.lm2#L80157)

  **Call shape [`ncmpi_put_vard_all`](../../docs/core_catalog/bindings/document.lm2#L80157):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vard_all(input_ncid input_varid input_filetype input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2336) · [LMX adapter: document.lm2:80126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80126) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6bfb4fdf667f0047).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn`](../../docs/core_catalog/bindings/document.lm2#L82534)

  Begin of {put,get}_varn{kind}

  **Call shape [`ncmpi_put_varn`](../../docs/core_catalog/bindings/document.lm2#L82534):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2077) · [LMX adapter: document.lm2:82510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82510) · [pnetcdf.h.in:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2080) · [LMX adapter: document.lm2:82510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82510)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_394d6d1b0c9dc6fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_all`](../../docs/core_catalog/bindings/document.lm2#L82550)

  **Call shape [`ncmpi_put_varn_all`](../../docs/core_catalog/bindings/document.lm2#L82550):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_all(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2084) · [LMX adapter: document.lm2:82510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82510) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0b16cffe46346000).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_double`](../../docs/core_catalog/bindings/document.lm2#L82152)

  **Call shape [`ncmpi_put_varn_double`](../../docs/core_catalog/bindings/document.lm2#L82152):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_double(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2143) · [LMX adapter: document.lm2:82135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82135) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e61856bc1c3937d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L82164)

  **Call shape [`ncmpi_put_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L82164):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_double_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2147) · [LMX adapter: document.lm2:82135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82135) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_855220d833146e22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_float`](../../docs/core_catalog/bindings/document.lm2#L82186)

  **Call shape [`ncmpi_put_varn_float`](../../docs/core_catalog/bindings/document.lm2#L82186):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_float(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2134) · [LMX adapter: document.lm2:82169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82169) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2efbe546fa87b39c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L82198)

  **Call shape [`ncmpi_put_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L82198):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_float_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2138) · [LMX adapter: document.lm2:82169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82169) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cb6160b7187fff29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_int`](../../docs/core_catalog/bindings/document.lm2#L82220)

  **Call shape [`ncmpi_put_varn_int`](../../docs/core_catalog/bindings/document.lm2#L82220):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_int(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2125) · [LMX adapter: document.lm2:82203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82203) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7df598219ed1f3d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L82232)

  **Call shape [`ncmpi_put_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L82232):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_int_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2129) · [LMX adapter: document.lm2:82203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82203) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9a368516964c54ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_long`](../../docs/core_catalog/bindings/document.lm2#L82254)

  **Call shape [`ncmpi_put_varn_long`](../../docs/core_catalog/bindings/document.lm2#L82254):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_long(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2191) · [LMX adapter: document.lm2:82237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82237) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_661172691db38724).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L82266)

  **Call shape [`ncmpi_put_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L82266):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_long_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2195) · [LMX adapter: document.lm2:82237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82237) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f3aeca68eede7a10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L82288)

  **Call shape [`ncmpi_put_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L82288):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2152) · [LMX adapter: document.lm2:82271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82271) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_214805e92d8a0469).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L82300)

  **Call shape [`ncmpi_put_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L82300):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_longlong_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2156) · [LMX adapter: document.lm2:82271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82271) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4a5419eaca42cfd0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L82322)

  **Call shape [`ncmpi_put_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L82322):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_schar(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2107) · [LMX adapter: document.lm2:82305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82305) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8b8cea0d4fe896f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L82334)

  **Call shape [`ncmpi_put_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L82334):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_schar_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2111) · [LMX adapter: document.lm2:82305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82305) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0bb572bbbfbdb70b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_short`](../../docs/core_catalog/bindings/document.lm2#L82356)

  **Call shape [`ncmpi_put_varn_short`](../../docs/core_catalog/bindings/document.lm2#L82356):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_short(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2116) · [LMX adapter: document.lm2:82339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82339) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0cc980f061720d0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L82368)

  **Call shape [`ncmpi_put_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L82368):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_short_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2120) · [LMX adapter: document.lm2:82339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82339) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e619b770245fa9f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_text`](../../docs/core_catalog/bindings/document.lm2#L82118)

  **Call shape [`ncmpi_put_varn_text`](../../docs/core_catalog/bindings/document.lm2#L82118):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_text(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2098) · [LMX adapter: document.lm2:82101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82101) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_87200fc1269ae1a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L82130)

  **Call shape [`ncmpi_put_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L82130):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_text_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2102) · [LMX adapter: document.lm2:82101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82101) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_accc4b344a31f5d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L82391)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L82391):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2161) · [LMX adapter: document.lm2:82373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82373) · [pnetcdf.h.in:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2164) · [LMX adapter: document.lm2:82373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82373)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3c58c540225e671e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L82403)

  **Call shape [`ncmpi_put_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L82403):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_uchar_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2168) · [LMX adapter: document.lm2:82373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82373) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0a97ec3d6179ac29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L82425)

  **Call shape [`ncmpi_put_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L82425):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_uint(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2182) · [LMX adapter: document.lm2:82408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82408) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed33f564e6793b59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L82437)

  **Call shape [`ncmpi_put_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L82437):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_uint_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2186) · [LMX adapter: document.lm2:82408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82408) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7ad6b24789cc13a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82459)

  **Call shape [`ncmpi_put_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82459):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_ulonglong(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2200) · [LMX adapter: document.lm2:82442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82442) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c059a50422628606).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L82471)

  **Call shape [`ncmpi_put_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L82471):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_ulonglong_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2204) · [LMX adapter: document.lm2:82442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82442) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0603084e050b44a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L82493)

  **Call shape [`ncmpi_put_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L82493):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_ushort(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2173) · [LMX adapter: document.lm2:82476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82476) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_196d5ecfcdd4ae54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L82505)

  **Call shape [`ncmpi_put_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L82505):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_ushort_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2177) · [LMX adapter: document.lm2:82476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82476) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_acc6256b24f9323b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### One element

The index contains one coordinate for each variable dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document\netcdf\ncmpi_put_var1`](../../docs/core_catalog/bindings/document.lm2#L84214)

  Begin {put,get}_var1

  **Call shape [`ncmpi_put_var1`](../../docs/core_catalog/bindings/document.lm2#L84214):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1(input_ncid input_varid input_start input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1068) · [LMX adapter: document.lm2:84195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84195) · [pnetcdf.h.in:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1071) · [LMX adapter: document.lm2:84195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_507e43c419d0e0a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_all`](../../docs/core_catalog/bindings/document.lm2#L84227)

  **Call shape [`ncmpi_put_var1_all`](../../docs/core_catalog/bindings/document.lm2#L84227):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_all(input_ncid input_varid input_start input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1074) · [LMX adapter: document.lm2:84195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84195) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9b3a9836a0bb0abe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L83578)

  **Call shape [`ncmpi_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L83578):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_double(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1113) · [LMX adapter: document.lm2:83566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83566) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_97c3abcc708dfe37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L83587)

  **Call shape [`ncmpi_put_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L83587):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_double_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1116) · [LMX adapter: document.lm2:83566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83566) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_72f95b144c046d12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L83635)

  **Call shape [`ncmpi_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L83635):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_float(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1106) · [LMX adapter: document.lm2:83623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83623) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ee9bbf874ca9f832).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L83644)

  **Call shape [`ncmpi_put_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L83644):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_float_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1109) · [LMX adapter: document.lm2:83623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83623) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8a4e5693cd8f219).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L83692)

  **Call shape [`ncmpi_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L83692):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_int(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1099) · [LMX adapter: document.lm2:83680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83680) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9a3fdad40979aa7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L83701)

  **Call shape [`ncmpi_put_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L83701):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_int_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1102) · [LMX adapter: document.lm2:83680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83680) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c66f543bf80fa56f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L83749)

  **Call shape [`ncmpi_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L83749):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_long(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1207) · [LMX adapter: document.lm2:83737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83737) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4b8a4061565cbb7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L83758)

  **Call shape [`ncmpi_put_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L83758):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_long_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1210) · [LMX adapter: document.lm2:83737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83737) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c0afe7e1f4485625).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L83806)

  **Call shape [`ncmpi_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L83806):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_longlong(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1120) · [LMX adapter: document.lm2:83794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83794) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3a2ae59eb64a967f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L83815)

  **Call shape [`ncmpi_put_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L83815):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_longlong_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1123) · [LMX adapter: document.lm2:83794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83794) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1a66a63bd4ac8301).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L83863)

  **Call shape [`ncmpi_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L83863):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_schar(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1085) · [LMX adapter: document.lm2:83851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83851) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e3c76487ab12bb12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L83872)

  **Call shape [`ncmpi_put_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L83872):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_schar_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1088) · [LMX adapter: document.lm2:83851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83851) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b10d4d027d89385f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L83920)

  **Call shape [`ncmpi_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L83920):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_short(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1092) · [LMX adapter: document.lm2:83908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83908) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fa8dded5f39b6546).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L83929)

  **Call shape [`ncmpi_put_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L83929):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_short_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1095) · [LMX adapter: document.lm2:83908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83908) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_aaa63c83bedcd624).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L83521)

  **Call shape [`ncmpi_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L83521):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_text(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1078) · [LMX adapter: document.lm2:83509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83509) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_898e4f025d5400b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L83530)

  **Call shape [`ncmpi_put_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L83530):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_text_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1081) · [LMX adapter: document.lm2:83509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83509) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_502d9dd551a5e09f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L83978)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L83978):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_uchar(input_ncid input_varid input_start input_op)
  ```

  <a id="worked-capi_cdc3ed8c77fbc5d7"></a>
  **LMX example · `ncmpi_put_var1_uchar`**

  Check whether `ncmpi_put_var1_uchar` succeeded.

  ```lm2
  int: status := document\netcdf\pnetcdf\ncmpi_put_var1_uchar(ncid varid start op)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1183) · [LMX adapter: document.lm2:83965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83965) · [pnetcdf.h.in:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1186) · [LMX adapter: document.lm2:83965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83965)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cdc3ed8c77fbc5d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L83987)

  **Call shape [`ncmpi_put_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L83987):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_uchar_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1189) · [LMX adapter: document.lm2:83965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83965) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ec2ab1cf3220e7d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L84036)

  **Call shape [`ncmpi_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L84036):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_uint(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1200) · [LMX adapter: document.lm2:84024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84024) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_901c62ff611092d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L84045)

  **Call shape [`ncmpi_put_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L84045):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_uint_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1203) · [LMX adapter: document.lm2:84024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84024) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7a3bd95fb33658c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84093)

  **Call shape [`ncmpi_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84093):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_ulonglong(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1214) · [LMX adapter: document.lm2:84081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84081) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_911a914081d019a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84102)

  **Call shape [`ncmpi_put_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84102):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_ulonglong_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1217) · [LMX adapter: document.lm2:84081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84081) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bd553e8016b0b986).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L84150)

  **Call shape [`ncmpi_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L84150):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_ushort(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1193) · [LMX adapter: document.lm2:84138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84138) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_47a857fd9d08933b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L84159)

  **Call shape [`ncmpi_put_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L84159):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_ushort_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1196) · [LMX adapter: document.lm2:84138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84138) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0a7788ea5c8e92b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Rectangular blocks

start specifies the origin; count gives the number of elements along each axis.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `count` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document\netcdf\ncmpi_put_vara`](../../docs/core_catalog/bindings/document.lm2#L85257)

  Begin {put,get}_vara

  **Call shape [`ncmpi_put_vara`](../../docs/core_catalog/bindings/document.lm2#L85257):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara(input_ncid input_varid input_start input_count input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1401) · [LMX adapter: document.lm2:85235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85235) · [pnetcdf.h.in:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1404) · [LMX adapter: document.lm2:85235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85235)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a92beb1f2b86ad46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_all`](../../docs/core_catalog/bindings/document.lm2#L85272)

  **Call shape [`ncmpi_put_vara_all`](../../docs/core_catalog/bindings/document.lm2#L85272):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_all(input_ncid input_varid input_start input_count input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1408) · [LMX adapter: document.lm2:85235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85235) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5ecc8db25246d36f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L84464)

  **Call shape [`ncmpi_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L84464):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_double(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1449) · [LMX adapter: document.lm2:84449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84449) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_53d8b7a08dfb43ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L84475)

  **Call shape [`ncmpi_put_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L84475):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_double_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1452) · [LMX adapter: document.lm2:84449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84449) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_61c380eb019e8d2d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L84531)

  **Call shape [`ncmpi_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L84531):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_float(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1441) · [LMX adapter: document.lm2:84516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84516) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a1057395f99ba86d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L84542)

  **Call shape [`ncmpi_put_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L84542):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_float_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1445) · [LMX adapter: document.lm2:84516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84516) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5e068f6d7e84058d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L84598)

  **Call shape [`ncmpi_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L84598):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_int(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1434) · [LMX adapter: document.lm2:84583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84583) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e2056e057f5f34e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L84609)

  **Call shape [`ncmpi_put_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L84609):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_int_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1437) · [LMX adapter: document.lm2:84583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84583) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e6f70baa660eda95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L84665)

  **Call shape [`ncmpi_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L84665):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_long(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1545) · [LMX adapter: document.lm2:84650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84650) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_907d55e218922994).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L84676)

  **Call shape [`ncmpi_put_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L84676):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_long_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1548) · [LMX adapter: document.lm2:84650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84650) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_af5acfdd4272ec88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L84732)

  **Call shape [`ncmpi_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L84732):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_longlong(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1456) · [LMX adapter: document.lm2:84717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84717) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9baf7c261d5fbb47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L84743)

  **Call shape [`ncmpi_put_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L84743):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_longlong_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1459) · [LMX adapter: document.lm2:84717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84717) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ee510775a2818515).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L84799)

  **Call shape [`ncmpi_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L84799):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_schar(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1420) · [LMX adapter: document.lm2:84784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84784) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_12a2c5552f61d55e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L84810)

  **Call shape [`ncmpi_put_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L84810):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_schar_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1423) · [LMX adapter: document.lm2:84784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84784) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_791bbb4de38de7c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L84866)

  **Call shape [`ncmpi_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L84866):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_short(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1427) · [LMX adapter: document.lm2:84851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84851) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2a47e0154587cbea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L84877)

  **Call shape [`ncmpi_put_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L84877):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_short_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1430) · [LMX adapter: document.lm2:84851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84851) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c3e41c87752ee017).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L84397)

  **Call shape [`ncmpi_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L84397):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_text(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1413) · [LMX adapter: document.lm2:84382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84382) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_31bde62c0463f69f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L84408)

  **Call shape [`ncmpi_put_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L84408):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_text_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1416) · [LMX adapter: document.lm2:84382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84382) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8919ca3562b123d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L84934)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L84934):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_uchar(input_ncid input_varid input_start input_count input_op)
  ```

  <a id="worked-capi_43e553dd2754f141"></a>
  **LMX example · `ncmpi_put_vara_uchar`**

  Check whether `ncmpi_put_vara_uchar` succeeded.

  ```lm2
  int: status := document\netcdf\pnetcdf\ncmpi_put_vara_uchar(ncid varid start count op)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1521) · [LMX adapter: document.lm2:84918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84918) · [pnetcdf.h.in:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1524) · [LMX adapter: document.lm2:84918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84918)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_43e553dd2754f141).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84945)

  **Call shape [`ncmpi_put_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84945):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_uchar_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1527) · [LMX adapter: document.lm2:84918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84918) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_85821cf86a31494f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L85002)

  **Call shape [`ncmpi_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L85002):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_uint(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1538) · [LMX adapter: document.lm2:84987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84987) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09342850f0bd0dc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L85013)

  **Call shape [`ncmpi_put_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L85013):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_uint_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1541) · [LMX adapter: document.lm2:84987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84987) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8c5953965416483b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85069)

  **Call shape [`ncmpi_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85069):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_ulonglong(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1552) · [LMX adapter: document.lm2:85054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85054) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d965ab7ff2ff927e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L85080)

  **Call shape [`ncmpi_put_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L85080):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_ulonglong_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1555) · [LMX adapter: document.lm2:85054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85054) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a71448af1a2f10bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L85136)

  **Call shape [`ncmpi_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L85136):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_ushort(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1531) · [LMX adapter: document.lm2:85121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85121) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_92921ae311235386).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L85147)

  **Call shape [`ncmpi_put_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L85147):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_ushort_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1534) · [LMX adapter: document.lm2:85121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85121) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ccc0aa8ebbd7f0aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Strided blocks

stride selects the distance between adjacent elements along each file dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `count` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stride` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document\netcdf\ncmpi_put_vars`](../../docs/core_catalog/bindings/document.lm2#L88504)

  Begin {put,get}_vars

  **Call shape [`ncmpi_put_vars`](../../docs/core_catalog/bindings/document.lm2#L88504):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars(input_ncid input_varid input_start input_count input_stride input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1597) · [LMX adapter: document.lm2:88479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88479) · [pnetcdf.h.in:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1600) · [LMX adapter: document.lm2:88479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88479)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_38539cb1bc11d3c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_all`](../../docs/core_catalog/bindings/document.lm2#L88521)

  **Call shape [`ncmpi_put_vars_all`](../../docs/core_catalog/bindings/document.lm2#L88521):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_all(input_ncid input_varid input_start input_count input_stride input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1604) · [LMX adapter: document.lm2:88479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88479) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_051d96e78b654e43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L86243)

  **Call shape [`ncmpi_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L86243):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_double(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1654) · [LMX adapter: document.lm2:86225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86225) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0d4c71c86b79172e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L86256)

  **Call shape [`ncmpi_put_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L86256):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_double_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1658) · [LMX adapter: document.lm2:86225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86225) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_25b56b8c79ea82b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L87406)

  **Call shape [`ncmpi_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L87406):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_float(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1645) · [LMX adapter: document.lm2:87388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87388) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_793b5c6006bd1284).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L87419)

  **Call shape [`ncmpi_put_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L87419):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_float_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1649) · [LMX adapter: document.lm2:87388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87388) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_baf2c70abacb4d4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L86530)

  **Call shape [`ncmpi_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L86530):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_int(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1636) · [LMX adapter: document.lm2:86512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86512) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5052431151e19a8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L86543)

  **Call shape [`ncmpi_put_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L86543):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_int_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1640) · [LMX adapter: document.lm2:86512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86512) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_25e2e972eb1430ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L88307)

  **Call shape [`ncmpi_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L88307):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_long(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1764) · [LMX adapter: document.lm2:88289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88289) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2c18580850005588).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L88320)

  **Call shape [`ncmpi_put_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L88320):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_long_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1768) · [LMX adapter: document.lm2:88289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88289) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_020e646cb7d0e578).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L87120)

  **Call shape [`ncmpi_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L87120):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_longlong(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1663) · [LMX adapter: document.lm2:87102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87102) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bba739cd719cb3a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L87133)

  **Call shape [`ncmpi_put_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L87133):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_longlong_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1667) · [LMX adapter: document.lm2:87102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87102) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_223d7b0778498ed4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L88187)

  **Call shape [`ncmpi_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L88187):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_schar(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1618) · [LMX adapter: document.lm2:88169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88169) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f625f0fe6122d239).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88200)

  **Call shape [`ncmpi_put_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88200):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_schar_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1622) · [LMX adapter: document.lm2:88169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88169) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_814dc80be39a0bb5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L86140)

  **Call shape [`ncmpi_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L86140):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_short(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1627) · [LMX adapter: document.lm2:86122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86122) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e0feb2bddfae2d6f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L86153)

  **Call shape [`ncmpi_put_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L86153):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_short_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1631) · [LMX adapter: document.lm2:86122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86122) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c0ce78ad755912a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86699)

  **Call shape [`ncmpi_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86699):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_text(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1609) · [LMX adapter: document.lm2:86681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86681) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7eacf3f1ade9bc28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L86712)

  **Call shape [`ncmpi_put_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L86712):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_text_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1613) · [LMX adapter: document.lm2:86681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86681) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0541566737421800).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L86104)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L86104):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_uchar(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  <a id="worked-capi_208b6d39e80cdcf7"></a>
  **LMX example · `ncmpi_put_vars_uchar`**

  Check whether `ncmpi_put_vars_uchar` succeeded.

  ```lm2
  int: status := document\netcdf\pnetcdf\ncmpi_put_vars_uchar(ncid varid start count stride op)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1734) · [LMX adapter: document.lm2:86085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86085) · [pnetcdf.h.in:1737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1737) · [LMX adapter: document.lm2:86085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_208b6d39e80cdcf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L86117)

  **Call shape [`ncmpi_put_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L86117):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_uchar_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1741) · [LMX adapter: document.lm2:86085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86085) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8fb0e470bc68d3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L86320)

  **Call shape [`ncmpi_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L86320):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_uint(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1755) · [LMX adapter: document.lm2:86302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86302) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bdf95377f7f67750).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L86333)

  **Call shape [`ncmpi_put_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L86333):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_uint_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1759) · [LMX adapter: document.lm2:86302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86302) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_026cc56a2a627de2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88053)

  **Call shape [`ncmpi_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88053):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_ulonglong(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1773) · [LMX adapter: document.lm2:88035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88035) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b815198284e2e7b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88066)

  **Call shape [`ncmpi_put_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88066):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_ulonglong_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1777) · [LMX adapter: document.lm2:88035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88035) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a88d1b9c60baf763).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L89069)

  **Call shape [`ncmpi_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L89069):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_ushort(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1746) · [LMX adapter: document.lm2:89051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89051) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a200b3e20c39977c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L89082)

  **Call shape [`ncmpi_put_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L89082):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_ushort_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1750) · [LMX adapter: document.lm2:89051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89051) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fc0f24a7799910a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Mapping a block in memory

imap specifies per-axis element spacing in memory, separately from file strides.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `count` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stride`, `imap` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document\netcdf\ncmpi_put_varm`](../../docs/core_catalog/bindings/document.lm2#L86897)

  Begin {put,get}_varm

  **Call shape [`ncmpi_put_varm`](../../docs/core_catalog/bindings/document.lm2#L86897):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm(input_ncid input_varid input_start input_count input_stride input_imap input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1830) · [LMX adapter: document.lm2:86869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86869) · [pnetcdf.h.in:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1833) · [LMX adapter: document.lm2:86869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86869)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_70e8f375a2619d63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_all`](../../docs/core_catalog/bindings/document.lm2#L86916)

  **Call shape [`ncmpi_put_varm_all`](../../docs/core_catalog/bindings/document.lm2#L86916):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_all(input_ncid input_varid input_start input_count input_stride input_imap input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1838) · [LMX adapter: document.lm2:86869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86869) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1e86c69fbb473784).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L87276)

  **Call shape [`ncmpi_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L87276):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1889) · [LMX adapter: document.lm2:87255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87255) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8a35342eb66f068d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L87291)

  **Call shape [`ncmpi_put_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L87291):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_double_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1893) · [LMX adapter: document.lm2:87255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87255) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5e47072a09f796ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85875)

  **Call shape [`ncmpi_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85875):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1880) · [LMX adapter: document.lm2:85854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85854) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6fa32504fdc1e7e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L85890)

  **Call shape [`ncmpi_put_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L85890):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_float_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1884) · [LMX adapter: document.lm2:85854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85854) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_89acc4a6c4c39b03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L87751)

  **Call shape [`ncmpi_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L87751):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1871) · [LMX adapter: document.lm2:87730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87730) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c31f731adae763c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L87766)

  **Call shape [`ncmpi_put_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L87766):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_int_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1875) · [LMX adapter: document.lm2:87730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87730) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fe1ef525375e388b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86779)

  **Call shape [`ncmpi_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86779):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:2011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2011) · [LMX adapter: document.lm2:86758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86758) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_00a36d6519e4e74d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L86794)

  **Call shape [`ncmpi_put_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L86794):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_long_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2015) · [LMX adapter: document.lm2:86758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86758) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_33e5848bfdcbfd11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L87940)

  **Call shape [`ncmpi_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L87940):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1898) · [LMX adapter: document.lm2:87919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87919) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e29cd8a1d2ff2726).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L87955)

  **Call shape [`ncmpi_put_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L87955):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_longlong_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1902) · [LMX adapter: document.lm2:87919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87919) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dd9b583a007b60e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86942)

  **Call shape [`ncmpi_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86942):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1853) · [LMX adapter: document.lm2:86921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86921) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6db4c5ea456816d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L86957)

  **Call shape [`ncmpi_put_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L86957):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_schar_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1857) · [LMX adapter: document.lm2:86921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86921) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bc5143c7cc6b077d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L88588)

  **Call shape [`ncmpi_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L88588):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1862) · [LMX adapter: document.lm2:88567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88567) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e35a084d3c4a0364).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L88603)

  **Call shape [`ncmpi_put_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L88603):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_short_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1866) · [LMX adapter: document.lm2:88567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88567) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bd4215674ac0491f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86003)

  **Call shape [`ncmpi_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86003):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1844) · [LMX adapter: document.lm2:85982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85982) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7f27710f9f0262d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L86018)

  **Call shape [`ncmpi_put_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L86018):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_text_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1848) · [LMX adapter: document.lm2:85982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85982) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b6ca24764b56ee24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L87082)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L87082):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  <a id="worked-capi_4b4bfb7bbe6e8037"></a>
  **LMX example · `ncmpi_put_varm_uchar`**

  Check whether `ncmpi_put_varm_uchar` succeeded.

  ```lm2
  int: status := document\netcdf\pnetcdf\ncmpi_put_varm_uchar(ncid varid start count stride imap op)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1981) · [LMX adapter: document.lm2:87060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87060) · [pnetcdf.h.in:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1984) · [LMX adapter: document.lm2:87060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87060)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4b4bfb7bbe6e8037).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L87097)

  **Call shape [`ncmpi_put_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L87097):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_uchar_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1988) · [LMX adapter: document.lm2:87060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87060) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_560d06174867c5cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86983)

  **Call shape [`ncmpi_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86983):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2002) · [LMX adapter: document.lm2:86962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86962) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c322768a385c0c9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L86998)

  **Call shape [`ncmpi_put_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L86998):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_uint_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2006) · [LMX adapter: document.lm2:86962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86962) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1c34c0a2a9a226ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87317)

  **Call shape [`ncmpi_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87317):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2020) · [LMX adapter: document.lm2:87296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87296) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c4ea836cb07290a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L87332)

  **Call shape [`ncmpi_put_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L87332):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_ulonglong_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2024) · [LMX adapter: document.lm2:87296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87296) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1c5e23f0cd3c8f6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L87235)

  **Call shape [`ncmpi_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L87235):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1993) · [LMX adapter: document.lm2:87214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87214) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3f7d153144a4f532).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L87250)

  **Call shape [`ncmpi_put_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L87250):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_ushort_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1997) · [LMX adapter: document.lm2:87214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87214) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7bb2ef0812c9b579).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Whole variables

PnetCDF _all variants are collective; iget/iput return requests for later completion.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document\netcdf\ncmpi_put_var`](../../docs/core_catalog/bindings/document.lm2#L81420)

  Begin {put,get}_var

  **Call shape [`ncmpi_put_var`](../../docs/core_catalog/bindings/document.lm2#L81420):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var(input_ncid input_varid input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1258) · [LMX adapter: document.lm2:81404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81404) · [pnetcdf.h.in:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1261) · [LMX adapter: document.lm2:81404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81404)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b90618c8b54d3f91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_all`](../../docs/core_catalog/bindings/document.lm2#L81431)

  **Call shape [`ncmpi_put_var_all`](../../docs/core_catalog/bindings/document.lm2#L81431):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_all(input_ncid input_varid input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1265) · [LMX adapter: document.lm2:81404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81404) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fce69fc0fcc788fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L80894)

  **Call shape [`ncmpi_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L80894):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_double(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1294) · [LMX adapter: document.lm2:80885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80885) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_da2cf57641af7097).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L80901)

  **Call shape [`ncmpi_put_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L80901):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_double_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1296) · [LMX adapter: document.lm2:80885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80885) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_118b6b9cf965fdf9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L80941)

  **Call shape [`ncmpi_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L80941):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_float(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1289) · [LMX adapter: document.lm2:80932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80932) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c57c73e0743e8c17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L80948)

  **Call shape [`ncmpi_put_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L80948):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_float_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1291) · [LMX adapter: document.lm2:80932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80932) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a0e08ceef3f8d9ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L80988)

  **Call shape [`ncmpi_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L80988):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_int(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1284) · [LMX adapter: document.lm2:80979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80979) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6d63999064d9ee71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L80995)

  **Call shape [`ncmpi_put_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L80995):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_int_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1286) · [LMX adapter: document.lm2:80979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80979) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6f9c0237ba1dc5c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

  <a id="scenario-more_data_pnetcdf_collective"></a>
  **Perform collective PnetCDF I/O**

  Open PnetCDF on MPI_COMM_SELF, a communicator containing one process. Collective operations involve every process in that communicator; this gives a self-contained file round trip.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/scientific_formats_pnetcdf.lm2"

  PnetcdfCollective:
      return: int
      run:
          int: file
          int: dimension
          int: variable
          [3]int: input := [3, 6, 9]
          [3]int: output
          Standard\assert(PnetcdfNative\initialize() = PnetcdfNative\MPI_SUCCESS())
          Standard\assert(document\netcdf\ncmpi_create(PnetcdfNative\MPI_COMM_SELF(), "parallel.nc", PnetcdfNative\NC_CLOBBER(), PnetcdfNative\MPI_INFO_NULL(), @file) = PnetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\ncmpi_def_dim(file, "sample", 3, @dimension) = PnetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\ncmpi_def_var(file, "readings", PnetcdfNative\NC_INT(), 1, @dimension, @variable) = PnetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\ncmpi_enddef(file) = PnetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\ncmpi_put_var_int_all(file, variable, @input[0]) = PnetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\ncmpi_close(file) = PnetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\ncmpi_open(PnetcdfNative\MPI_COMM_SELF(), "parallel.nc", PnetcdfNative\NC_NOWRITE(), PnetcdfNative\MPI_INFO_NULL(), @file) = PnetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\ncmpi_inq_varid(file, "readings", @variable) = PnetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\ncmpi_get_var_int_all(file, variable, @output[0]) = PnetcdfNative\NC_NOERR())
          Standard\assert(Standard\memcmp(@input[0], @output[0], 3 * sizeof(input[0])) = 0)
          Standard\assert(document\netcdf\ncmpi_close(file) = PnetcdfNative\NC_NOERR() && Standard\remove("parallel.nc") = 0)
          Standard\assert(PnetcdfNative\finalize() = PnetcdfNative\MPI_SUCCESS())
          Standard\puts("PnetCDF collective values: 3, 6, 9")
          return: 0
  ```

  Writing and reading recover integers 3, 6, 9. Close and remove the file, then finalize MPI; extending to several processes requires the same operation order.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pnetcdf_collective.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pnetcdf_collective.lm3&lang=en&ref=main#line-1)

- [`document\netcdf\ncmpi_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L81035)

  **Call shape [`ncmpi_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L81035):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_long(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1364) · [LMX adapter: document.lm2:81026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81026) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f61376aaa41f16dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L81042)

  **Call shape [`ncmpi_put_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L81042):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_long_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1366) · [LMX adapter: document.lm2:81026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81026) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_297d29de6700279b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L81082)

  **Call shape [`ncmpi_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L81082):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_longlong(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1299) · [LMX adapter: document.lm2:81073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81073) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6f2d5b440d833dbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L81089)

  **Call shape [`ncmpi_put_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L81089):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_longlong_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1301) · [LMX adapter: document.lm2:81073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81073) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0d0eff4854cbc32d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L81129)

  **Call shape [`ncmpi_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L81129):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_schar(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1274) · [LMX adapter: document.lm2:81120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81120) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_63a2c00743fac2a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L81136)

  **Call shape [`ncmpi_put_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L81136):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_schar_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1276) · [LMX adapter: document.lm2:81120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81120) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d8dfd3b0eb840719).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L81176)

  **Call shape [`ncmpi_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L81176):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_short(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1279) · [LMX adapter: document.lm2:81167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81167) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8bacbccec4223b7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L81183)

  **Call shape [`ncmpi_put_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L81183):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_short_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1281) · [LMX adapter: document.lm2:81167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81167) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7001dbba036310b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L80257)

  **Call shape [`ncmpi_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L80257):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_text(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1269) · [LMX adapter: document.lm2:80248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80248) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_057c068b75107d86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L80264)

  **Call shape [`ncmpi_put_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L80264):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_text_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1271) · [LMX adapter: document.lm2:80248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80248) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b2c46e91eb1d68d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L81224)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L81224):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_uchar(input_ncid input_varid input_op)
  ```

  <a id="worked-capi_cf4781082b156fa7"></a>
  **LMX example · `ncmpi_put_var_uchar`**

  Check whether `ncmpi_put_var_uchar` succeeded.

  ```lm2
  int: status := document\netcdf\pnetcdf\ncmpi_put_var_uchar(ncid varid op)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1346) · [LMX adapter: document.lm2:81214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81214) · [pnetcdf.h.in:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1349) · [LMX adapter: document.lm2:81214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81214)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cf4781082b156fa7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L81231)

  **Call shape [`ncmpi_put_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L81231):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_uchar_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1351) · [LMX adapter: document.lm2:81214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81214) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bb8e1a90bc49ab0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L81272)

  **Call shape [`ncmpi_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L81272):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_uint(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1359) · [LMX adapter: document.lm2:81263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81263) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea684fac51b6d5e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L81279)

  **Call shape [`ncmpi_put_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L81279):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_uint_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1361) · [LMX adapter: document.lm2:81263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81263) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5f8d12c0afcb5115).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81319)

  **Call shape [`ncmpi_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81319):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_ulonglong(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1369) · [LMX adapter: document.lm2:81310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81310) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_544cc366385f6b82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L81326)

  **Call shape [`ncmpi_put_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L81326):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_ulonglong_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1371) · [LMX adapter: document.lm2:81310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81310) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8ac8dd88f6af4c0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L81366)

  **Call shape [`ncmpi_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L81366):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_ushort(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1354) · [LMX adapter: document.lm2:81357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81357) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7918f9e9f124dcd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L81373)

  **Call shape [`ncmpi_put_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L81373):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_ushort_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1356) · [LMX adapter: document.lm2:81357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81357) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e01078dc9561aa24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Variable-length data, caches and format interfaces

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op`, `datap` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `startp`, `countp`, `indexp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stridep`, `imapp` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |

- [`document\netcdf\ncrecput`](../../docs/core_catalog/bindings/document.lm2#L76877)

  **Result:** 0 for success, -1 for error.

  **Call shape [`ncrecput`](../../docs/core_catalog/bindings/document.lm2#L76877):**

  ```lm2
  document\netcdf\netcdf\ncrecput(input_ncid input_recnum input_datap)
  ```

  <a id="worked-capi_ff7c2f6b919d93f9"></a>
  **LMX example · `ncrecput`**

  Check whether `ncrecput` succeeded.

  ```lm2
  int: status := document\netcdf\netcdf\ncrecput(ncid recnum datap)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dv2i.c:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1754)

  Source: [dv2i.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1738) · [netcdf.h:2154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2154) · [LMX adapter: document.lm2:76867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76867)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ff7c2f6b919d93f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncvarput`](../../docs/core_catalog/bindings/document.lm2#L72830)

  **Result:** 0 for success or -1 for failure.

  **Call shape [`ncvarput`](../../docs/core_catalog/bindings/document.lm2#L72830):**

  ```lm2
  document\netcdf\netcdf\ncvarput(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dv2i.c:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1040)

  Source: [dv2i.c:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1024) · [netcdf.h:2121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2121) · [LMX adapter: document.lm2:72816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72816)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_94d1e29f5b1d09b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncvarput1`](../../docs/core_catalog/bindings/document.lm2#L72866)

  **Result:** 0 for success or -1 for failure.

  **Call shape [`ncvarput1`](../../docs/core_catalog/bindings/document.lm2#L72866):**

  ```lm2
  document\netcdf\netcdf\ncvarput1(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dv2i.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-965)

  Source: [dv2i.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-950) · [netcdf.h:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2115) · [LMX adapter: document.lm2:72854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72854)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_39b1f2ce5d6fc5f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncvarputg`](../../docs/core_catalog/bindings/document.lm2#L72746)

  **Result:** 0 for success or -1 for failure.

  **Call shape [`ncvarputg`](../../docs/core_catalog/bindings/document.lm2#L72746):**

  ```lm2
  document\netcdf\netcdf\ncvarputg(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dv2i.c:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1231)

  Source: [dv2i.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1213) · [netcdf.h:2137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2137) · [LMX adapter: document.lm2:72728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72728)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5eb529f3dbea9c4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncvarputs`](../../docs/core_catalog/bindings/document.lm2#L72790)

  **Result:** 0 for success or -1 for failure.

  **Call shape [`ncvarputs`](../../docs/core_catalog/bindings/document.lm2#L72790):**

  ```lm2
  document\netcdf\netcdf\ncvarputs(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dv2i.c:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1125)

  Source: [dv2i.c:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1108) · [netcdf.h:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2129) · [LMX adapter: document.lm2:72774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72774)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7dee1f9aa8798747).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
