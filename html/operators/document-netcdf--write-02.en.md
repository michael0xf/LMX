# Writing variables — 2

Writing variables — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69551) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L78686) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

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

- [`document.netcdf\ncmpi_mput_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L90057)

  **Call shape [`ncmpi_mput_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L90057):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_schar_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3669) · [LMX adapter: document.lm2:90024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90024) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a9f29e00998a6370).

  <a id="reading-method-capi_a9f29e00998a6370"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L91055)

  **Call shape [`ncmpi_mput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L91055):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_short(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3683) · [LMX adapter: document.lm2:91038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91038) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8a4d4d3bfb04c022).

  <a id="reading-method-capi_8a4d4d3bfb04c022"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L91069)

  **Call shape [`ncmpi_mput_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L91069):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_short_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3687) · [LMX adapter: document.lm2:91038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91038) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_87ef3e2b8a369ff9).

  <a id="reading-method-capi_87ef3e2b8a369ff9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L90719)

  **Call shape [`ncmpi_mput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L90719):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_text(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3656) · [LMX adapter: document.lm2:90702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90702) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_19538546620be8c4).

  <a id="reading-method-capi_19538546620be8c4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L90733)

  **Call shape [`ncmpi_mput_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L90733):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_text_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3660) · [LMX adapter: document.lm2:90702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90702) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3983b3e718ed4cf0).

  <a id="reading-method-capi_3983b3e718ed4cf0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L91888)

  **Call shape [`ncmpi_mput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L91888):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_uchar(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3674) · [LMX adapter: document.lm2:91870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91870) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f08472c2514a660a).

  <a id="reading-method-capi_f08472c2514a660a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L91903)

  **Call shape [`ncmpi_mput_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L91903):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_uchar_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3678) · [LMX adapter: document.lm2:91870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91870) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f322a7b70e6533c9).

  <a id="reading-method-capi_f322a7b70e6533c9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L92182)

  **Call shape [`ncmpi_mput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L92182):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_uint(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3710) · [LMX adapter: document.lm2:92164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92164) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d44e339abbaf59dc).

  <a id="reading-method-capi_d44e339abbaf59dc"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L92197)

  **Call shape [`ncmpi_mput_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L92197):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_uint_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3714) · [LMX adapter: document.lm2:92164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92164) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f6da2c3f0d3b47cb).

  <a id="reading-method-capi_f6da2c3f0d3b47cb"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L92398)

  **Call shape [`ncmpi_mput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L92398):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_ulonglong(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3755) · [LMX adapter: document.lm2:92380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92380) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_868c60c9f080d45f).

  <a id="reading-method-capi_868c60c9f080d45f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L92413)

  **Call shape [`ncmpi_mput_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L92413):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_ulonglong_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3759) · [LMX adapter: document.lm2:92380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92380) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56987289d30c062d).

  <a id="reading-method-capi_56987289d30c062d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L90246)

  **Call shape [`ncmpi_mput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L90246):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_ushort(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3692) · [LMX adapter: document.lm2:90228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90228) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_eaf432d41d40a8d3).

  <a id="reading-method-capi_eaf432d41d40a8d3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L90261)

  **Call shape [`ncmpi_mput_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L90261):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_ushort_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3696) · [LMX adapter: document.lm2:90228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90228) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fd07001a179628c8).

  <a id="reading-method-capi_fd07001a179628c8"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm`](../../docs/core_catalog/bindings/document.lm2#L89835)

  **Call shape [`ncmpi_mput_varm`](../../docs/core_catalog/bindings/document.lm2#L89835):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3885) · [LMX adapter: document.lm2:89808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89808) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9776b27cd16c31e0).

  <a id="reading-method-capi_9776b27cd16c31e0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_all`](../../docs/core_catalog/bindings/document.lm2#L89857)

  **Call shape [`ncmpi_mput_varm_all`](../../docs/core_catalog/bindings/document.lm2#L89857):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3890) · [LMX adapter: document.lm2:89808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89808) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a5b8e40ecf3bc565).

  <a id="reading-method-capi_a5b8e40ecf3bc565"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L91095)

  **Call shape [`ncmpi_mput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L91095):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_double(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3995) · [LMX adapter: document.lm2:91074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91074) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_587f1c68994c8b56).

  <a id="reading-method-capi_587f1c68994c8b56"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L91113)

  **Call shape [`ncmpi_mput_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L91113):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_double_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:4000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4000) · [LMX adapter: document.lm2:91074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91074) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ab7e8e10fff2a44e).

  <a id="reading-method-capi_ab7e8e10fff2a44e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L90083)

  **Call shape [`ncmpi_mput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L90083):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_float(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3984) · [LMX adapter: document.lm2:90062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90062) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_70f72e76165d263d).

  <a id="reading-method-capi_70f72e76165d263d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L90101)

  **Call shape [`ncmpi_mput_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L90101):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_float_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3989) · [LMX adapter: document.lm2:90062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90062) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f331564bf118b6f9).

  <a id="reading-method-capi_f331564bf118b6f9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L89743)

  **Call shape [`ncmpi_mput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L89743):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_int(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3951) · [LMX adapter: document.lm2:89722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89722) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_31351b4ec5cacdf5).

  <a id="reading-method-capi_31351b4ec5cacdf5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L89761)

  **Call shape [`ncmpi_mput_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L89761):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_int_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3956) · [LMX adapter: document.lm2:89722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89722) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_358702da1ca0531e).

  <a id="reading-method-capi_358702da1ca0531e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L90205)

  **Call shape [`ncmpi_mput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L90205):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_long(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3973) · [LMX adapter: document.lm2:90184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90184) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_92f71bf46f0c3997).

  <a id="reading-method-capi_92f71bf46f0c3997"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L90223)

  **Call shape [`ncmpi_mput_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L90223):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_long_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3978) · [LMX adapter: document.lm2:90184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90184) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_292ba7dae49091fe).

  <a id="reading-method-capi_292ba7dae49091fe"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L89484)

  **Call shape [`ncmpi_mput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L89484):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_longlong(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:4006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4006) · [LMX adapter: document.lm2:89462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89462) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cadef1f543f19733).

  <a id="reading-method-capi_cadef1f543f19733"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89503)

  **Call shape [`ncmpi_mput_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89503):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_longlong_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:4011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4011) · [LMX adapter: document.lm2:89462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89462) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09b3663767c592a7).

  <a id="reading-method-capi_09b3663767c592a7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L91014)

  **Call shape [`ncmpi_mput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L91014):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_schar(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3907) · [LMX adapter: document.lm2:90992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90992) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed5682781b2743a1).

  <a id="reading-method-capi_ed5682781b2743a1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L91033)

  **Call shape [`ncmpi_mput_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L91033):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_schar_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3912) · [LMX adapter: document.lm2:90992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90992) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_45f1a647284f3227).

  <a id="reading-method-capi_45f1a647284f3227"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L92555)

  **Call shape [`ncmpi_mput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L92555):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_short(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3929) · [LMX adapter: document.lm2:92534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92534) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dbce94d4de85956d).

  <a id="reading-method-capi_dbce94d4de85956d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L92573)

  **Call shape [`ncmpi_mput_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L92573):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_short_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3934) · [LMX adapter: document.lm2:92534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92534) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2cb8b0f6405d7a14).

  <a id="reading-method-capi_2cb8b0f6405d7a14"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L91263)

  **Call shape [`ncmpi_mput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L91263):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_text(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3896) · [LMX adapter: document.lm2:91242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91242) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8330438a82e7e5ca).

  <a id="reading-method-capi_8330438a82e7e5ca"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L91281)

  **Call shape [`ncmpi_mput_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L91281):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_text_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3901) · [LMX adapter: document.lm2:91242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91242) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_17aff97e5c1a605a).

  <a id="reading-method-capi_17aff97e5c1a605a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L89958)

  **Call shape [`ncmpi_mput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L89958):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_uchar(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3918) · [LMX adapter: document.lm2:89936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89936) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d3e45d0ea56a4232).

  <a id="reading-method-capi_d3e45d0ea56a4232"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L89977)

  **Call shape [`ncmpi_mput_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L89977):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_uchar_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3923) · [LMX adapter: document.lm2:89936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89936) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c08c1e016f1a9a85).

  <a id="reading-method-capi_c08c1e016f1a9a85"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L92356)

  **Call shape [`ncmpi_mput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L92356):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_uint(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3962) · [LMX adapter: document.lm2:92334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92334) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_43752c4bc8082a11).

  <a id="reading-method-capi_43752c4bc8082a11"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L92375)

  **Call shape [`ncmpi_mput_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L92375):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_uint_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3967) · [LMX adapter: document.lm2:92334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92334) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c25f4decb6929929).

  <a id="reading-method-capi_c25f4decb6929929"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L92224)

  **Call shape [`ncmpi_mput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L92224):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_ulonglong(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:4017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4017) · [LMX adapter: document.lm2:92202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92202) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09f797d6874d3832).

  <a id="reading-method-capi_09f797d6874d3832"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L92243)

  **Call shape [`ncmpi_mput_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L92243):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_ulonglong_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:4022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4022) · [LMX adapter: document.lm2:92202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92202) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c2410401d930b053).

  <a id="reading-method-capi_c2410401d930b053"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L91424)

  **Call shape [`ncmpi_mput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L91424):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_ushort(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3940) · [LMX adapter: document.lm2:91402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91402) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c86ce603c5d95800).

  <a id="reading-method-capi_c86ce603c5d95800"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L91443)

  **Call shape [`ncmpi_mput_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L91443):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_varm_ushort_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_buf)
  ```

  Source: [pnetcdf.h.in:3945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3945) · [LMX adapter: document.lm2:91402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91402) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_27ae78f163a70846).

  <a id="reading-method-capi_27ae78f163a70846"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars`](../../docs/core_catalog/bindings/document.lm2#L92013)

  **Call shape [`ncmpi_mput_vars`](../../docs/core_catalog/bindings/document.lm2#L92013):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars(input_ncid input_num input_varids input_starts input_counts input_strides input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3765) · [LMX adapter: document.lm2:91988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91988) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9b7764d0ada3eb64).

  <a id="reading-method-capi_9b7764d0ada3eb64"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_all`](../../docs/core_catalog/bindings/document.lm2#L92033)

  **Call shape [`ncmpi_mput_vars_all`](../../docs/core_catalog/bindings/document.lm2#L92033):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3771) · [LMX adapter: document.lm2:91988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91988) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_af2addd42afa179c).

  <a id="reading-method-capi_af2addd42afa179c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L92597)

  **Call shape [`ncmpi_mput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L92597):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_double(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3858) · [LMX adapter: document.lm2:92578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92578) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4cd24007d7bf5dc0).

  <a id="reading-method-capi_4cd24007d7bf5dc0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L92613)

  **Call shape [`ncmpi_mput_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L92613):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_double_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3862) · [LMX adapter: document.lm2:92578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92578) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_95cb5167ccdd46e3).

  <a id="reading-method-capi_95cb5167ccdd46e3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L90565)

  **Call shape [`ncmpi_mput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L90565):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_float(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3849) · [LMX adapter: document.lm2:90546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90546) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_19c5ba812b079e6b).

  <a id="reading-method-capi_19c5ba812b079e6b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L90581)

  **Call shape [`ncmpi_mput_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L90581):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_float_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3853) · [LMX adapter: document.lm2:90546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90546) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a38b787ee64cc5b9).

  <a id="reading-method-capi_a38b787ee64cc5b9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L92143)

  **Call shape [`ncmpi_mput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L92143):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_int(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3822) · [LMX adapter: document.lm2:92124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92124) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2c0719d38c8028a1).

  <a id="reading-method-capi_2c0719d38c8028a1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L92159)

  **Call shape [`ncmpi_mput_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L92159):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_int_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3826) · [LMX adapter: document.lm2:92124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92124) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f85dea11038e4217).

  <a id="reading-method-capi_f85dea11038e4217"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L91137)

  **Call shape [`ncmpi_mput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L91137):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_long(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3840) · [LMX adapter: document.lm2:91118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91118) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9cc7bc0c66bdb5ba).

  <a id="reading-method-capi_9cc7bc0c66bdb5ba"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L91153)

  **Call shape [`ncmpi_mput_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L91153):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_long_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3844) · [LMX adapter: document.lm2:91118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91118) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5a86543c8689b44b).

  <a id="reading-method-capi_5a86543c8689b44b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L90126)

  **Call shape [`ncmpi_mput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L90126):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_longlong(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3867) · [LMX adapter: document.lm2:90106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90106) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cffa930754e6a332).

  <a id="reading-method-capi_cffa930754e6a332"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L90143)

  **Call shape [`ncmpi_mput_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L90143):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_longlong_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3871) · [LMX adapter: document.lm2:90106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90106) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_418ae03700381967).

  <a id="reading-method-capi_418ae03700381967"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L91802)

  **Call shape [`ncmpi_mput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L91802):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_schar(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3786) · [LMX adapter: document.lm2:91782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91782) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ba73169ecc01f423).

  <a id="reading-method-capi_ba73169ecc01f423"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L91819)

  **Call shape [`ncmpi_mput_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L91819):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_schar_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3790) · [LMX adapter: document.lm2:91782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91782) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_68bc454c86f02620).

  <a id="reading-method-capi_68bc454c86f02620"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L92103)

  **Call shape [`ncmpi_mput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L92103):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_short(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3804) · [LMX adapter: document.lm2:92084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92084) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3519fa475cfe0c6f).

  <a id="reading-method-capi_3519fa475cfe0c6f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L92119)

  **Call shape [`ncmpi_mput_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L92119):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_short_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3808) · [LMX adapter: document.lm2:92084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92084) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3578d0e6c7282b8d).

  <a id="reading-method-capi_3578d0e6c7282b8d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L91305)

  **Call shape [`ncmpi_mput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L91305):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_text(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3777) · [LMX adapter: document.lm2:91286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91286) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7fc70d347c6bbebc).

  <a id="reading-method-capi_7fc70d347c6bbebc"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L91321)

  **Call shape [`ncmpi_mput_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L91321):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_text_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3781) · [LMX adapter: document.lm2:91286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91286) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8605cc9708cbf303).

  <a id="reading-method-capi_8605cc9708cbf303"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L90398)

  **Call shape [`ncmpi_mput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L90398):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_uchar(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3795) · [LMX adapter: document.lm2:90378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90378) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_67a527eea274b9fc).

  <a id="reading-method-capi_67a527eea274b9fc"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L90415)

  **Call shape [`ncmpi_mput_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L90415):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_uchar_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3799) · [LMX adapter: document.lm2:90378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90378) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0abe896effbec7f0).

  <a id="reading-method-capi_0abe896effbec7f0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L91592)

  **Call shape [`ncmpi_mput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L91592):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_uint(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3831) · [LMX adapter: document.lm2:91572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91572) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3a040acdb38d3452).

  <a id="reading-method-capi_3a040acdb38d3452"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L91609)

  **Call shape [`ncmpi_mput_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L91609):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_uint_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3835) · [LMX adapter: document.lm2:91572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91572) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2d2c8a9c4639eb7b).

  <a id="reading-method-capi_2d2c8a9c4639eb7b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L91716)

  **Call shape [`ncmpi_mput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L91716):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_ulonglong(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3876) · [LMX adapter: document.lm2:91696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91696) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dd6e120bbe6f0709).

  <a id="reading-method-capi_dd6e120bbe6f0709"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L91733)

  **Call shape [`ncmpi_mput_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L91733):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_ulonglong_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3880) · [LMX adapter: document.lm2:91696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91696) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2042b0d727453771).

  <a id="reading-method-capi_2042b0d727453771"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L89786)

  **Call shape [`ncmpi_mput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L89786):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_ushort(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3813) · [LMX adapter: document.lm2:89766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89766) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_563b7c7999f60279).

  <a id="reading-method-capi_563b7c7999f60279"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_mput_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L89803)

  **Call shape [`ncmpi_mput_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L89803):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vars_ushort_all(input_ncid input_num input_varids input_starts input_counts input_strides input_buf)
  ```

  Source: [pnetcdf.h.in:3817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3817) · [LMX adapter: document.lm2:89766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89766) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2f128ad8c80dd876).

  <a id="reading-method-capi_2f128ad8c80dd876"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vard`](../../docs/core_catalog/bindings/document.lm2#L79018)

  **Call shape [`ncmpi_put_vard`](../../docs/core_catalog/bindings/document.lm2#L79018):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vard(input_ncid input_varid input_filetype input_ip input_bufcount input_buftype)
  ```

  <a id="worked-capi_09266ce868242a0a"></a>
  **LMX example · `ncmpi_put_vard`**

  Check whether `ncmpi_put_vard` succeeded.

  ```lm2
  int:
      status := document.netcdf\pnetcdf\ncmpi_put_vard(ncid varid filetype ip bufcount buftype)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2333) · [LMX adapter: document.lm2:79001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79001) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09266ce868242a0a).

  <a id="reading-method-capi_09266ce868242a0a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vard_all`](../../docs/core_catalog/bindings/document.lm2#L79031)

  **Call shape [`ncmpi_put_vard_all`](../../docs/core_catalog/bindings/document.lm2#L79031):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vard_all(input_ncid input_varid input_filetype input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2336) · [LMX adapter: document.lm2:79001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79001) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6bfb4fdf667f0047).

  <a id="reading-method-capi_6bfb4fdf667f0047"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn`](../../docs/core_catalog/bindings/document.lm2#L81256)

  Begin of {put,get}_varn{kind}

  **Call shape [`ncmpi_put_varn`](../../docs/core_catalog/bindings/document.lm2#L81256):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2077) · [LMX adapter: document.lm2:81235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81235) · [pnetcdf.h.in:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2080) · [LMX adapter: document.lm2:81235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81235)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_394d6d1b0c9dc6fd).

  <a id="reading-method-capi_394d6d1b0c9dc6fd"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_all`](../../docs/core_catalog/bindings/document.lm2#L81272)

  **Call shape [`ncmpi_put_varn_all`](../../docs/core_catalog/bindings/document.lm2#L81272):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_all(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2084) · [LMX adapter: document.lm2:81235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81235) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0b16cffe46346000).

  <a id="reading-method-capi_0b16cffe46346000"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_double`](../../docs/core_catalog/bindings/document.lm2#L80907)

  **Call shape [`ncmpi_put_varn_double`](../../docs/core_catalog/bindings/document.lm2#L80907):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_double(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2143) · [LMX adapter: document.lm2:80893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80893) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e61856bc1c3937d5).

  <a id="reading-method-capi_e61856bc1c3937d5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L80919)

  **Call shape [`ncmpi_put_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L80919):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_double_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2147) · [LMX adapter: document.lm2:80893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80893) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_855220d833146e22).

  <a id="reading-method-capi_855220d833146e22"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80938)

  **Call shape [`ncmpi_put_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80938):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_float(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2134) · [LMX adapter: document.lm2:80924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80924) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2efbe546fa87b39c).

  <a id="reading-method-capi_2efbe546fa87b39c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L80950)

  **Call shape [`ncmpi_put_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L80950):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_float_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2138) · [LMX adapter: document.lm2:80924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80924) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cb6160b7187fff29).

  <a id="reading-method-capi_cb6160b7187fff29"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_int`](../../docs/core_catalog/bindings/document.lm2#L80969)

  **Call shape [`ncmpi_put_varn_int`](../../docs/core_catalog/bindings/document.lm2#L80969):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_int(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2125) · [LMX adapter: document.lm2:80955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80955) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7df598219ed1f3d5).

  <a id="reading-method-capi_7df598219ed1f3d5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L80981)

  **Call shape [`ncmpi_put_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L80981):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_int_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2129) · [LMX adapter: document.lm2:80955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80955) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9a368516964c54ee).

  <a id="reading-method-capi_9a368516964c54ee"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81000)

  **Call shape [`ncmpi_put_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81000):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_long(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2191) · [LMX adapter: document.lm2:80986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80986) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_661172691db38724).

  <a id="reading-method-capi_661172691db38724"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L81012)

  **Call shape [`ncmpi_put_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L81012):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_long_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2195) · [LMX adapter: document.lm2:80986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80986) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f3aeca68eede7a10).

  <a id="reading-method-capi_f3aeca68eede7a10"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81031)

  **Call shape [`ncmpi_put_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81031):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2152) · [LMX adapter: document.lm2:81017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81017) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_214805e92d8a0469).

  <a id="reading-method-capi_214805e92d8a0469"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L81043)

  **Call shape [`ncmpi_put_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L81043):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_longlong_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2156) · [LMX adapter: document.lm2:81017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81017) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4a5419eaca42cfd0).

  <a id="reading-method-capi_4a5419eaca42cfd0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81062)

  **Call shape [`ncmpi_put_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81062):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_schar(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2107) · [LMX adapter: document.lm2:81048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81048) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8b8cea0d4fe896f4).

  <a id="reading-method-capi_8b8cea0d4fe896f4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L81074)

  **Call shape [`ncmpi_put_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L81074):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_schar_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2111) · [LMX adapter: document.lm2:81048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81048) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0bb572bbbfbdb70b).

  <a id="reading-method-capi_0bb572bbbfbdb70b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81093)

  **Call shape [`ncmpi_put_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81093):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_short(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2116) · [LMX adapter: document.lm2:81079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81079) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0cc980f061720d0f).

  <a id="reading-method-capi_0cc980f061720d0f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L81105)

  **Call shape [`ncmpi_put_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L81105):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_short_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2120) · [LMX adapter: document.lm2:81079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81079) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e619b770245fa9f4).

  <a id="reading-method-capi_e619b770245fa9f4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_text`](../../docs/core_catalog/bindings/document.lm2#L80876)

  **Call shape [`ncmpi_put_varn_text`](../../docs/core_catalog/bindings/document.lm2#L80876):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_text(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2098) · [LMX adapter: document.lm2:80862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80862) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_87200fc1269ae1a1).

  <a id="reading-method-capi_87200fc1269ae1a1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L80888)

  **Call shape [`ncmpi_put_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L80888):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_text_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2102) · [LMX adapter: document.lm2:80862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80862) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_accc4b344a31f5d7).

  <a id="reading-method-capi_accc4b344a31f5d7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81125)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81125):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2161) · [LMX adapter: document.lm2:81110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81110) · [pnetcdf.h.in:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2164) · [LMX adapter: document.lm2:81110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81110)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3c58c540225e671e).

  <a id="reading-method-capi_3c58c540225e671e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L81137)

  **Call shape [`ncmpi_put_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L81137):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_uchar_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2168) · [LMX adapter: document.lm2:81110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81110) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0a97ec3d6179ac29).

  <a id="reading-method-capi_0a97ec3d6179ac29"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81156)

  **Call shape [`ncmpi_put_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81156):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_uint(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2182) · [LMX adapter: document.lm2:81142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81142) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed33f564e6793b59).

  <a id="reading-method-capi_ed33f564e6793b59"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L81168)

  **Call shape [`ncmpi_put_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L81168):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_uint_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2186) · [LMX adapter: document.lm2:81142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81142) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7ad6b24789cc13a5).

  <a id="reading-method-capi_7ad6b24789cc13a5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81187)

  **Call shape [`ncmpi_put_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81187):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_ulonglong(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2200) · [LMX adapter: document.lm2:81173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81173) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c059a50422628606).

  <a id="reading-method-capi_c059a50422628606"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L81199)

  **Call shape [`ncmpi_put_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L81199):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_ulonglong_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2204) · [LMX adapter: document.lm2:81173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81173) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0603084e050b44a5).

  <a id="reading-method-capi_0603084e050b44a5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L81218)

  **Call shape [`ncmpi_put_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L81218):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_ushort(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2173) · [LMX adapter: document.lm2:81204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81204) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_196d5ecfcdd4ae54).

  <a id="reading-method-capi_196d5ecfcdd4ae54"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L81230)

  **Call shape [`ncmpi_put_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L81230):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varn_ushort_all(input_ncid input_varid input_num input_starts input_counts input_op)
  ```

  Source: [pnetcdf.h.in:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2177) · [LMX adapter: document.lm2:81204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81204) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_acc6256b24f9323b).

  <a id="reading-method-capi_acc6256b24f9323b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### One element

The index contains one coordinate for each variable dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document.netcdf\ncmpi_put_var1`](../../docs/core_catalog/bindings/document.lm2#L82822)

  Begin {put,get}_var1

  **Call shape [`ncmpi_put_var1`](../../docs/core_catalog/bindings/document.lm2#L82822):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1(input_ncid input_varid input_start input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1068) · [LMX adapter: document.lm2:82804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82804) · [pnetcdf.h.in:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1071) · [LMX adapter: document.lm2:82804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82804)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_507e43c419d0e0a6).

  <a id="reading-method-capi_507e43c419d0e0a6"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_all`](../../docs/core_catalog/bindings/document.lm2#L82835)

  **Call shape [`ncmpi_put_var1_all`](../../docs/core_catalog/bindings/document.lm2#L82835):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_all(input_ncid input_varid input_start input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1074) · [LMX adapter: document.lm2:82804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82804) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9b3a9836a0bb0abe).

  <a id="reading-method-capi_9b3a9836a0bb0abe"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L82208)

  **Call shape [`ncmpi_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L82208):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_double(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1113) · [LMX adapter: document.lm2:82197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82197) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_97c3abcc708dfe37).

  <a id="reading-method-capi_97c3abcc708dfe37"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L82217)

  **Call shape [`ncmpi_put_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L82217):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_double_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1116) · [LMX adapter: document.lm2:82197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82197) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_72f95b144c046d12).

  <a id="reading-method-capi_72f95b144c046d12"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L82263)

  **Call shape [`ncmpi_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L82263):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_float(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1106) · [LMX adapter: document.lm2:82252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82252) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ee9bbf874ca9f832).

  <a id="reading-method-capi_ee9bbf874ca9f832"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L82272)

  **Call shape [`ncmpi_put_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L82272):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_float_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1109) · [LMX adapter: document.lm2:82252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82252) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8a4e5693cd8f219).

  <a id="reading-method-capi_f8a4e5693cd8f219"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L82318)

  **Call shape [`ncmpi_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L82318):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_int(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1099) · [LMX adapter: document.lm2:82307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82307) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9a3fdad40979aa7a).

  <a id="reading-method-capi_9a3fdad40979aa7a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L82327)

  **Call shape [`ncmpi_put_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L82327):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_int_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1102) · [LMX adapter: document.lm2:82307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82307) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c66f543bf80fa56f).

  <a id="reading-method-capi_c66f543bf80fa56f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L82373)

  **Call shape [`ncmpi_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L82373):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_long(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1207) · [LMX adapter: document.lm2:82362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82362) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4b8a4061565cbb7a).

  <a id="reading-method-capi_4b8a4061565cbb7a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L82382)

  **Call shape [`ncmpi_put_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L82382):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_long_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1210) · [LMX adapter: document.lm2:82362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82362) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c0afe7e1f4485625).

  <a id="reading-method-capi_c0afe7e1f4485625"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L82428)

  **Call shape [`ncmpi_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L82428):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_longlong(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1120) · [LMX adapter: document.lm2:82417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82417) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3a2ae59eb64a967f).

  <a id="reading-method-capi_3a2ae59eb64a967f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L82437)

  **Call shape [`ncmpi_put_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L82437):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_longlong_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1123) · [LMX adapter: document.lm2:82417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82417) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1a66a63bd4ac8301).

  <a id="reading-method-capi_1a66a63bd4ac8301"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L82483)

  **Call shape [`ncmpi_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L82483):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_schar(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1085) · [LMX adapter: document.lm2:82472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82472) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e3c76487ab12bb12).

  <a id="reading-method-capi_e3c76487ab12bb12"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L82492)

  **Call shape [`ncmpi_put_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L82492):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_schar_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1088) · [LMX adapter: document.lm2:82472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82472) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b10d4d027d89385f).

  <a id="reading-method-capi_b10d4d027d89385f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L82538)

  **Call shape [`ncmpi_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L82538):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_short(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1092) · [LMX adapter: document.lm2:82527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82527) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fa8dded5f39b6546).

  <a id="reading-method-capi_fa8dded5f39b6546"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L82547)

  **Call shape [`ncmpi_put_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L82547):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_short_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1095) · [LMX adapter: document.lm2:82527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82527) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_aaa63c83bedcd624).

  <a id="reading-method-capi_aaa63c83bedcd624"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82153)

  **Call shape [`ncmpi_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82153):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_text(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1078) · [LMX adapter: document.lm2:82142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82142) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_898e4f025d5400b0).

  <a id="reading-method-capi_898e4f025d5400b0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L82162)

  **Call shape [`ncmpi_put_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L82162):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_text_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1081) · [LMX adapter: document.lm2:82142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82142) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_502d9dd551a5e09f).

  <a id="reading-method-capi_502d9dd551a5e09f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L82594)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L82594):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_uchar(input_ncid input_varid input_start input_op)
  ```

  <a id="worked-capi_cdc3ed8c77fbc5d7"></a>
  **LMX example · `ncmpi_put_var1_uchar`**

  Check whether `ncmpi_put_var1_uchar` succeeded.

  ```lm2
  int:
      status := document.netcdf\pnetcdf\ncmpi_put_var1_uchar(ncid varid start op)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1183) · [LMX adapter: document.lm2:82582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82582) · [pnetcdf.h.in:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1186) · [LMX adapter: document.lm2:82582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82582)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cdc3ed8c77fbc5d7).

  <a id="reading-method-capi_cdc3ed8c77fbc5d7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L82603)

  **Call shape [`ncmpi_put_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L82603):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_uchar_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1189) · [LMX adapter: document.lm2:82582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82582) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ec2ab1cf3220e7d4).

  <a id="reading-method-capi_ec2ab1cf3220e7d4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L82650)

  **Call shape [`ncmpi_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L82650):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_uint(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1200) · [LMX adapter: document.lm2:82639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82639) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_901c62ff611092d4).

  <a id="reading-method-capi_901c62ff611092d4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L82659)

  **Call shape [`ncmpi_put_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L82659):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_uint_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1203) · [LMX adapter: document.lm2:82639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82639) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7a3bd95fb33658c5).

  <a id="reading-method-capi_7a3bd95fb33658c5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82705)

  **Call shape [`ncmpi_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82705):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_ulonglong(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1214) · [LMX adapter: document.lm2:82694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82694) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_911a914081d019a4).

  <a id="reading-method-capi_911a914081d019a4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L82714)

  **Call shape [`ncmpi_put_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L82714):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_ulonglong_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1217) · [LMX adapter: document.lm2:82694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82694) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bd553e8016b0b986).

  <a id="reading-method-capi_bd553e8016b0b986"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L82760)

  **Call shape [`ncmpi_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L82760):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_ushort(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1193) · [LMX adapter: document.lm2:82749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82749) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_47a857fd9d08933b).

  <a id="reading-method-capi_47a857fd9d08933b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L82769)

  **Call shape [`ncmpi_put_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L82769):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var1_ushort_all(input_ncid input_varid input_start input_op)
  ```

  Source: [pnetcdf.h.in:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1196) · [LMX adapter: document.lm2:82749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82749) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0a7788ea5c8e92b7).

  <a id="reading-method-capi_0a7788ea5c8e92b7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Rectangular blocks

start specifies the origin; count gives the number of elements along each axis.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `count` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document.netcdf\ncmpi_put_vara`](../../docs/core_catalog/bindings/document.lm2#L83808)

  Begin {put,get}_vara

  **Call shape [`ncmpi_put_vara`](../../docs/core_catalog/bindings/document.lm2#L83808):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara(input_ncid input_varid input_start input_count input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1401) · [LMX adapter: document.lm2:83788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83788) · [pnetcdf.h.in:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1404) · [LMX adapter: document.lm2:83788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83788)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a92beb1f2b86ad46).

  <a id="reading-method-capi_a92beb1f2b86ad46"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_all`](../../docs/core_catalog/bindings/document.lm2#L83823)

  **Call shape [`ncmpi_put_vara_all`](../../docs/core_catalog/bindings/document.lm2#L83823):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_all(input_ncid input_varid input_start input_count input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1408) · [LMX adapter: document.lm2:83788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83788) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5ecc8db25246d36f).

  <a id="reading-method-capi_5ecc8db25246d36f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L83061)

  **Call shape [`ncmpi_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L83061):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_double(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1449) · [LMX adapter: document.lm2:83048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83048) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_53d8b7a08dfb43ec).

  <a id="reading-method-capi_53d8b7a08dfb43ec"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L83072)

  **Call shape [`ncmpi_put_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L83072):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_double_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1452) · [LMX adapter: document.lm2:83048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83048) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_61c380eb019e8d2d).

  <a id="reading-method-capi_61c380eb019e8d2d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L83124)

  **Call shape [`ncmpi_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L83124):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_float(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1441) · [LMX adapter: document.lm2:83111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83111) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a1057395f99ba86d).

  <a id="reading-method-capi_a1057395f99ba86d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L83135)

  **Call shape [`ncmpi_put_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L83135):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_float_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1445) · [LMX adapter: document.lm2:83111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83111) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5e068f6d7e84058d).

  <a id="reading-method-capi_5e068f6d7e84058d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L83187)

  **Call shape [`ncmpi_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L83187):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_int(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1434) · [LMX adapter: document.lm2:83174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83174) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e2056e057f5f34e1).

  <a id="reading-method-capi_e2056e057f5f34e1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L83198)

  **Call shape [`ncmpi_put_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L83198):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_int_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1437) · [LMX adapter: document.lm2:83174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83174) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e6f70baa660eda95).

  <a id="reading-method-capi_e6f70baa660eda95"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L83250)

  **Call shape [`ncmpi_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L83250):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_long(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1545) · [LMX adapter: document.lm2:83237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83237) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_907d55e218922994).

  <a id="reading-method-capi_907d55e218922994"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L83261)

  **Call shape [`ncmpi_put_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L83261):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_long_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1548) · [LMX adapter: document.lm2:83237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83237) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_af5acfdd4272ec88).

  <a id="reading-method-capi_af5acfdd4272ec88"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L83313)

  **Call shape [`ncmpi_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L83313):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_longlong(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1456) · [LMX adapter: document.lm2:83300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83300) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9baf7c261d5fbb47).

  <a id="reading-method-capi_9baf7c261d5fbb47"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L83324)

  **Call shape [`ncmpi_put_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L83324):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_longlong_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1459) · [LMX adapter: document.lm2:83300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83300) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ee510775a2818515).

  <a id="reading-method-capi_ee510775a2818515"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L83376)

  **Call shape [`ncmpi_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L83376):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_schar(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1420) · [LMX adapter: document.lm2:83363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83363) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_12a2c5552f61d55e).

  <a id="reading-method-capi_12a2c5552f61d55e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L83387)

  **Call shape [`ncmpi_put_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L83387):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_schar_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1423) · [LMX adapter: document.lm2:83363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83363) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_791bbb4de38de7c3).

  <a id="reading-method-capi_791bbb4de38de7c3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L83439)

  **Call shape [`ncmpi_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L83439):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_short(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1427) · [LMX adapter: document.lm2:83426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83426) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2a47e0154587cbea).

  <a id="reading-method-capi_2a47e0154587cbea"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L83450)

  **Call shape [`ncmpi_put_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L83450):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_short_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1430) · [LMX adapter: document.lm2:83426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83426) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c3e41c87752ee017).

  <a id="reading-method-capi_c3e41c87752ee017"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L82998)

  **Call shape [`ncmpi_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L82998):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_text(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1413) · [LMX adapter: document.lm2:82985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82985) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_31bde62c0463f69f).

  <a id="reading-method-capi_31bde62c0463f69f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L83009)

  **Call shape [`ncmpi_put_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L83009):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_text_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1416) · [LMX adapter: document.lm2:82985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82985) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8919ca3562b123d).

  <a id="reading-method-capi_f8919ca3562b123d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L83503)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L83503):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_uchar(input_ncid input_varid input_start input_count input_op)
  ```

  <a id="worked-capi_43e553dd2754f141"></a>
  **LMX example · `ncmpi_put_vara_uchar`**

  Check whether `ncmpi_put_vara_uchar` succeeded.

  ```lm2
  int:
      status := document.netcdf\pnetcdf\ncmpi_put_vara_uchar(ncid varid start count op)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1521) · [LMX adapter: document.lm2:83489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83489) · [pnetcdf.h.in:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1524) · [LMX adapter: document.lm2:83489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83489)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_43e553dd2754f141).

  <a id="reading-method-capi_43e553dd2754f141"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L83514)

  **Call shape [`ncmpi_put_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L83514):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_uchar_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1527) · [LMX adapter: document.lm2:83489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83489) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_85821cf86a31494f).

  <a id="reading-method-capi_85821cf86a31494f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L83567)

  **Call shape [`ncmpi_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L83567):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_uint(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1538) · [LMX adapter: document.lm2:83554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83554) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09342850f0bd0dc0).

  <a id="reading-method-capi_09342850f0bd0dc0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L83578)

  **Call shape [`ncmpi_put_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L83578):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_uint_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1541) · [LMX adapter: document.lm2:83554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83554) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8c5953965416483b).

  <a id="reading-method-capi_8c5953965416483b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83630)

  **Call shape [`ncmpi_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83630):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_ulonglong(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1552) · [LMX adapter: document.lm2:83617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83617) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d965ab7ff2ff927e).

  <a id="reading-method-capi_d965ab7ff2ff927e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L83641)

  **Call shape [`ncmpi_put_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L83641):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_ulonglong_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1555) · [LMX adapter: document.lm2:83617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83617) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a71448af1a2f10bf).

  <a id="reading-method-capi_a71448af1a2f10bf"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L83693)

  **Call shape [`ncmpi_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L83693):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_ushort(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1531) · [LMX adapter: document.lm2:83680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83680) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_92921ae311235386).

  <a id="reading-method-capi_92921ae311235386"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L83704)

  **Call shape [`ncmpi_put_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L83704):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vara_ushort_all(input_ncid input_varid input_start input_count input_op)
  ```

  Source: [pnetcdf.h.in:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1534) · [LMX adapter: document.lm2:83680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83680) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ccc0aa8ebbd7f0aa).

  <a id="reading-method-capi_ccc0aa8ebbd7f0aa"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Strided blocks

stride selects the distance between adjacent elements along each file dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `count` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stride` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document.netcdf\ncmpi_put_vars`](../../docs/core_catalog/bindings/document.lm2#L86760)

  Begin {put,get}_vars

  **Call shape [`ncmpi_put_vars`](../../docs/core_catalog/bindings/document.lm2#L86760):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars(input_ncid input_varid input_start input_count input_stride input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1597) · [LMX adapter: document.lm2:86738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86738) · [pnetcdf.h.in:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1600) · [LMX adapter: document.lm2:86738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86738)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_38539cb1bc11d3c3).

  <a id="reading-method-capi_38539cb1bc11d3c3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_all`](../../docs/core_catalog/bindings/document.lm2#L86777)

  **Call shape [`ncmpi_put_vars_all`](../../docs/core_catalog/bindings/document.lm2#L86777):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_all(input_ncid input_varid input_start input_count input_stride input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1604) · [LMX adapter: document.lm2:86738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86738) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_051d96e78b654e43).

  <a id="reading-method-capi_051d96e78b654e43"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L84713)

  **Call shape [`ncmpi_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L84713):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_double(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1654) · [LMX adapter: document.lm2:84698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84698) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0d4c71c86b79172e).

  <a id="reading-method-capi_0d4c71c86b79172e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L84726)

  **Call shape [`ncmpi_put_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L84726):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_double_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1658) · [LMX adapter: document.lm2:84698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84698) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_25b56b8c79ea82b6).

  <a id="reading-method-capi_25b56b8c79ea82b6"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L85772)

  **Call shape [`ncmpi_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L85772):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_float(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1645) · [LMX adapter: document.lm2:85757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85757) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_793b5c6006bd1284).

  <a id="reading-method-capi_793b5c6006bd1284"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L85785)

  **Call shape [`ncmpi_put_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L85785):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_float_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1649) · [LMX adapter: document.lm2:85757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85757) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_baf2c70abacb4d4d).

  <a id="reading-method-capi_baf2c70abacb4d4d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L84975)

  **Call shape [`ncmpi_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L84975):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_int(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1636) · [LMX adapter: document.lm2:84960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84960) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5052431151e19a8b).

  <a id="reading-method-capi_5052431151e19a8b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L84988)

  **Call shape [`ncmpi_put_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L84988):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_int_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1640) · [LMX adapter: document.lm2:84960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84960) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_25e2e972eb1430ef).

  <a id="reading-method-capi_25e2e972eb1430ef"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L86580)

  **Call shape [`ncmpi_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L86580):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_long(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1764) · [LMX adapter: document.lm2:86565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86565) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2c18580850005588).

  <a id="reading-method-capi_2c18580850005588"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L86593)

  **Call shape [`ncmpi_put_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L86593):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_long_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1768) · [LMX adapter: document.lm2:86565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86565) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_020e646cb7d0e578).

  <a id="reading-method-capi_020e646cb7d0e578"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L85513)

  **Call shape [`ncmpi_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L85513):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_longlong(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1663) · [LMX adapter: document.lm2:85498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85498) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bba739cd719cb3a2).

  <a id="reading-method-capi_bba739cd719cb3a2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L85526)

  **Call shape [`ncmpi_put_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L85526):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_longlong_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1667) · [LMX adapter: document.lm2:85498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85498) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_223d7b0778498ed4).

  <a id="reading-method-capi_223d7b0778498ed4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L86474)

  **Call shape [`ncmpi_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L86474):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_schar(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1618) · [LMX adapter: document.lm2:86459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86459) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f625f0fe6122d239).

  <a id="reading-method-capi_f625f0fe6122d239"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L86487)

  **Call shape [`ncmpi_put_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L86487):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_schar_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1622) · [LMX adapter: document.lm2:86459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86459) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_814dc80be39a0bb5).

  <a id="reading-method-capi_814dc80be39a0bb5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L84620)

  **Call shape [`ncmpi_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L84620):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_short(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1627) · [LMX adapter: document.lm2:84605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84605) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e0feb2bddfae2d6f).

  <a id="reading-method-capi_e0feb2bddfae2d6f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L84633)

  **Call shape [`ncmpi_put_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L84633):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_short_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1631) · [LMX adapter: document.lm2:84605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84605) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c0ce78ad755912a8).

  <a id="reading-method-capi_c0ce78ad755912a8"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L85129)

  **Call shape [`ncmpi_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L85129):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_text(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1609) · [LMX adapter: document.lm2:85114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85114) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7eacf3f1ade9bc28).

  <a id="reading-method-capi_7eacf3f1ade9bc28"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L85142)

  **Call shape [`ncmpi_put_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L85142):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_text_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1613) · [LMX adapter: document.lm2:85114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85114) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0541566737421800).

  <a id="reading-method-capi_0541566737421800"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L84587)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L84587):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_uchar(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  <a id="worked-capi_208b6d39e80cdcf7"></a>
  **LMX example · `ncmpi_put_vars_uchar`**

  Check whether `ncmpi_put_vars_uchar` succeeded.

  ```lm2
  int:
      status := document.netcdf\pnetcdf\ncmpi_put_vars_uchar(ncid varid start count stride op)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1734) · [LMX adapter: document.lm2:84571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84571) · [pnetcdf.h.in:1737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1737) · [LMX adapter: document.lm2:84571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84571)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_208b6d39e80cdcf7).

  <a id="reading-method-capi_208b6d39e80cdcf7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84600)

  **Call shape [`ncmpi_put_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84600):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_uchar_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1741) · [LMX adapter: document.lm2:84571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84571) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8fb0e470bc68d3e).

  <a id="reading-method-capi_f8fb0e470bc68d3e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L84784)

  **Call shape [`ncmpi_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L84784):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_uint(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1755) · [LMX adapter: document.lm2:84769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84769) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bdf95377f7f67750).

  <a id="reading-method-capi_bdf95377f7f67750"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L84797)

  **Call shape [`ncmpi_put_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L84797):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_uint_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1759) · [LMX adapter: document.lm2:84769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84769) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_026cc56a2a627de2).

  <a id="reading-method-capi_026cc56a2a627de2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86353)

  **Call shape [`ncmpi_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86353):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_ulonglong(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1773) · [LMX adapter: document.lm2:86338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86338) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b815198284e2e7b9).

  <a id="reading-method-capi_b815198284e2e7b9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86366)

  **Call shape [`ncmpi_put_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86366):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_ulonglong_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1777) · [LMX adapter: document.lm2:86338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86338) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a88d1b9c60baf763).

  <a id="reading-method-capi_a88d1b9c60baf763"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L87272)

  **Call shape [`ncmpi_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L87272):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_ushort(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1746) · [LMX adapter: document.lm2:87257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87257) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a200b3e20c39977c).

  <a id="reading-method-capi_a200b3e20c39977c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L87285)

  **Call shape [`ncmpi_put_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L87285):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_vars_ushort_all(input_ncid input_varid input_start input_count input_stride input_op)
  ```

  Source: [pnetcdf.h.in:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1750) · [LMX adapter: document.lm2:87257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87257) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fc0f24a7799910a7).

  <a id="reading-method-capi_fc0f24a7799910a7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Mapping a block in memory

imap specifies per-axis element spacing in memory, separately from file strides.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `count` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stride`, `imap` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document.netcdf\ncmpi_put_varm`](../../docs/core_catalog/bindings/document.lm2#L85309)

  Begin {put,get}_varm

  **Call shape [`ncmpi_put_varm`](../../docs/core_catalog/bindings/document.lm2#L85309):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm(input_ncid input_varid input_start input_count input_stride input_imap input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1830) · [LMX adapter: document.lm2:85285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85285) · [pnetcdf.h.in:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1833) · [LMX adapter: document.lm2:85285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85285)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_70e8f375a2619d63).

  <a id="reading-method-capi_70e8f375a2619d63"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_all`](../../docs/core_catalog/bindings/document.lm2#L85328)

  **Call shape [`ncmpi_put_varm_all`](../../docs/core_catalog/bindings/document.lm2#L85328):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_all(input_ncid input_varid input_start input_count input_stride input_imap input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1838) · [LMX adapter: document.lm2:85285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85285) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1e86c69fbb473784).

  <a id="reading-method-capi_1e86c69fbb473784"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85653)

  **Call shape [`ncmpi_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85653):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1889) · [LMX adapter: document.lm2:85636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85636) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8a35342eb66f068d).

  <a id="reading-method-capi_8a35342eb66f068d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L85668)

  **Call shape [`ncmpi_put_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L85668):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_double_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1893) · [LMX adapter: document.lm2:85636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85636) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5e47072a09f796ae).

  <a id="reading-method-capi_5e47072a09f796ae"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L84378)

  **Call shape [`ncmpi_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L84378):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1880) · [LMX adapter: document.lm2:84361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84361) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6fa32504fdc1e7e8).

  <a id="reading-method-capi_6fa32504fdc1e7e8"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L84393)

  **Call shape [`ncmpi_put_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L84393):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_float_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1884) · [LMX adapter: document.lm2:84361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84361) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_89acc4a6c4c39b03).

  <a id="reading-method-capi_89acc4a6c4c39b03"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L86080)

  **Call shape [`ncmpi_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L86080):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1871) · [LMX adapter: document.lm2:86063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86063) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c31f731adae763c7).

  <a id="reading-method-capi_c31f731adae763c7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L86095)

  **Call shape [`ncmpi_put_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L86095):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_int_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1875) · [LMX adapter: document.lm2:86063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86063) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fe1ef525375e388b).

  <a id="reading-method-capi_fe1ef525375e388b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L85202)

  **Call shape [`ncmpi_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L85202):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:2011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2011) · [LMX adapter: document.lm2:85185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85185) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_00a36d6519e4e74d).

  <a id="reading-method-capi_00a36d6519e4e74d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L85217)

  **Call shape [`ncmpi_put_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L85217):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_long_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2015) · [LMX adapter: document.lm2:85185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85185) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_33e5848bfdcbfd11).

  <a id="reading-method-capi_33e5848bfdcbfd11"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L86251)

  **Call shape [`ncmpi_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L86251):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1898) · [LMX adapter: document.lm2:86234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86234) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e29cd8a1d2ff2726).

  <a id="reading-method-capi_e29cd8a1d2ff2726"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L86266)

  **Call shape [`ncmpi_put_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L86266):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_longlong_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1902) · [LMX adapter: document.lm2:86234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86234) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dd9b583a007b60e1).

  <a id="reading-method-capi_dd9b583a007b60e1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L85350)

  **Call shape [`ncmpi_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L85350):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1853) · [LMX adapter: document.lm2:85333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85333) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6db4c5ea456816d2).

  <a id="reading-method-capi_6db4c5ea456816d2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L85365)

  **Call shape [`ncmpi_put_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L85365):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_schar_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1857) · [LMX adapter: document.lm2:85333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85333) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bc5143c7cc6b077d).

  <a id="reading-method-capi_bc5143c7cc6b077d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86836)

  **Call shape [`ncmpi_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86836):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1862) · [LMX adapter: document.lm2:86819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86819) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e35a084d3c4a0364).

  <a id="reading-method-capi_e35a084d3c4a0364"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L86851)

  **Call shape [`ncmpi_put_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L86851):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_short_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1866) · [LMX adapter: document.lm2:86819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86819) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bd4215674ac0491f).

  <a id="reading-method-capi_bd4215674ac0491f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L84495)

  **Call shape [`ncmpi_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L84495):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1844) · [LMX adapter: document.lm2:84478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84478) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7f27710f9f0262d1).

  <a id="reading-method-capi_7f27710f9f0262d1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L84510)

  **Call shape [`ncmpi_put_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L84510):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_text_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1848) · [LMX adapter: document.lm2:84478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84478) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b6ca24764b56ee24).

  <a id="reading-method-capi_b6ca24764b56ee24"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L85478)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L85478):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  <a id="worked-capi_4b4bfb7bbe6e8037"></a>
  **LMX example · `ncmpi_put_varm_uchar`**

  Check whether `ncmpi_put_varm_uchar` succeeded.

  ```lm2
  int:
      status := document.netcdf\pnetcdf\ncmpi_put_varm_uchar(ncid varid start count stride imap op)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1981) · [LMX adapter: document.lm2:85460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85460) · [pnetcdf.h.in:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1984) · [LMX adapter: document.lm2:85460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85460)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4b4bfb7bbe6e8037).

  <a id="reading-method-capi_4b4bfb7bbe6e8037"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L85493)

  **Call shape [`ncmpi_put_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L85493):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_uchar_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1988) · [LMX adapter: document.lm2:85460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85460) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_560d06174867c5cc).

  <a id="reading-method-capi_560d06174867c5cc"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L85387)

  **Call shape [`ncmpi_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L85387):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2002) · [LMX adapter: document.lm2:85370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85370) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c322768a385c0c9e).

  <a id="reading-method-capi_c322768a385c0c9e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L85402)

  **Call shape [`ncmpi_put_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L85402):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_uint_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2006) · [LMX adapter: document.lm2:85370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85370) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1c34c0a2a9a226ee).

  <a id="reading-method-capi_1c34c0a2a9a226ee"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85690)

  **Call shape [`ncmpi_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85690):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2020) · [LMX adapter: document.lm2:85673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85673) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c4ea836cb07290a5).

  <a id="reading-method-capi_c4ea836cb07290a5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L85705)

  **Call shape [`ncmpi_put_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L85705):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_ulonglong_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2024) · [LMX adapter: document.lm2:85673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85673) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1c5e23f0cd3c8f6e).

  <a id="reading-method-capi_1c5e23f0cd3c8f6e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L85616)

  **Call shape [`ncmpi_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L85616):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1993) · [LMX adapter: document.lm2:85599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85599) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3f7d153144a4f532).

  <a id="reading-method-capi_3f7d153144a4f532"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L85631)

  **Call shape [`ncmpi_put_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L85631):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_varm_ushort_all(input_ncid input_varid input_start input_count input_stride input_imap input_op)
  ```

  Source: [pnetcdf.h.in:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1997) · [LMX adapter: document.lm2:85599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85599) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7bb2ef0812c9b579).

  <a id="reading-method-capi_7bb2ef0812c9b579"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Whole variables

PnetCDF _all variants are collective; iget/iput return requests for later completion.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document.netcdf\ncmpi_put_var`](../../docs/core_catalog/bindings/document.lm2#L80231)

  Begin {put,get}_var

  **Call shape [`ncmpi_put_var`](../../docs/core_catalog/bindings/document.lm2#L80231):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var(input_ncid input_varid input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1258) · [LMX adapter: document.lm2:80216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80216) · [pnetcdf.h.in:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1261) · [LMX adapter: document.lm2:80216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80216)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b90618c8b54d3f91).

  <a id="reading-method-capi_b90618c8b54d3f91"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_all`](../../docs/core_catalog/bindings/document.lm2#L80242)

  **Call shape [`ncmpi_put_var_all`](../../docs/core_catalog/bindings/document.lm2#L80242):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_all(input_ncid input_varid input_op input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1265) · [LMX adapter: document.lm2:80216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80216) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fce69fc0fcc788fc).

  <a id="reading-method-capi_fce69fc0fcc788fc"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L79727)

  **Call shape [`ncmpi_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L79727):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_double(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1294) · [LMX adapter: document.lm2:79719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79719) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_da2cf57641af7097).

  <a id="reading-method-capi_da2cf57641af7097"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L79734)

  **Call shape [`ncmpi_put_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L79734):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_double_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1296) · [LMX adapter: document.lm2:79719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79719) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_118b6b9cf965fdf9).

  <a id="reading-method-capi_118b6b9cf965fdf9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L79772)

  **Call shape [`ncmpi_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L79772):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_float(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1289) · [LMX adapter: document.lm2:79764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79764) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c57c73e0743e8c17).

  <a id="reading-method-capi_c57c73e0743e8c17"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L79779)

  **Call shape [`ncmpi_put_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L79779):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_float_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1291) · [LMX adapter: document.lm2:79764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79764) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a0e08ceef3f8d9ef).

  <a id="reading-method-capi_a0e08ceef3f8d9ef"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L79817)

  **Call shape [`ncmpi_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L79817):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_int(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1284) · [LMX adapter: document.lm2:79809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79809) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6d63999064d9ee71).

  <a id="reading-method-capi_6d63999064d9ee71"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L79824)

  **Call shape [`ncmpi_put_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L79824):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_int_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1286) · [LMX adapter: document.lm2:79809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79809) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6f9c0237ba1dc5c6).

  <a id="reading-method-capi_6f9c0237ba1dc5c6"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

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
          int: file dimension variable
          [3]int:
              input := [3, 6, 9]
              output
          standard.assert(scientific_formats_pnetcdf.initialize() = scientific_formats_pnetcdf.MPI_SUCCESS())
          standard.assert(document.netcdf\ncmpi_create(scientific_formats_pnetcdf.MPI_COMM_SELF(), "parallel.nc", scientific_formats_pnetcdf.NC_CLOBBER(), scientific_formats_pnetcdf.MPI_INFO_NULL(), @file) = scientific_formats_pnetcdf.NC_NOERR())
          standard.assert(document.netcdf\ncmpi_def_dim(file, "sample", 3, @dimension) = scientific_formats_pnetcdf.NC_NOERR())
          standard.assert(document.netcdf\ncmpi_def_var(file, "readings", scientific_formats_pnetcdf.NC_INT(), 1, @dimension, @variable) = scientific_formats_pnetcdf.NC_NOERR())
          standard.assert(document.netcdf\ncmpi_enddef(file) = scientific_formats_pnetcdf.NC_NOERR())
          standard.assert(document.netcdf\ncmpi_put_var_int_all(file, variable, @input[0]) = scientific_formats_pnetcdf.NC_NOERR())
          standard.assert(document.netcdf\ncmpi_close(file) = scientific_formats_pnetcdf.NC_NOERR())
          standard.assert(document.netcdf\ncmpi_open(scientific_formats_pnetcdf.MPI_COMM_SELF(), "parallel.nc", scientific_formats_pnetcdf.NC_NOWRITE(), scientific_formats_pnetcdf.MPI_INFO_NULL(), @file) = scientific_formats_pnetcdf.NC_NOERR())
          standard.assert(document.netcdf\ncmpi_inq_varid(file, "readings", @variable) = scientific_formats_pnetcdf.NC_NOERR())
          standard.assert(document.netcdf\ncmpi_get_var_int_all(file, variable, @output[0]) = scientific_formats_pnetcdf.NC_NOERR())
          standard.assert(standard.memcmp(@input[0], @output[0], 3 * sizeof(input[0])) = 0)
          standard.assert(document.netcdf\ncmpi_close(file) = scientific_formats_pnetcdf.NC_NOERR() && standard.remove("parallel.nc") = 0)
          standard.assert(scientific_formats_pnetcdf.finalize() = scientific_formats_pnetcdf.MPI_SUCCESS())
          standard.puts("PnetCDF collective values: 3, 6, 9")
          return: 0
  ```

  Writing and reading recover integers 3, 6, 9. Close and remove the file, then finalize MPI; extending to several processes requires the same operation order.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pnetcdf_collective.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pnetcdf_collective.lm3&lang=en&ref=main#line-1)

- [`document.netcdf\ncmpi_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L79862)

  **Call shape [`ncmpi_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L79862):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_long(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1364) · [LMX adapter: document.lm2:79854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79854) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f61376aaa41f16dc).

  <a id="reading-method-capi_f61376aaa41f16dc"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L79869)

  **Call shape [`ncmpi_put_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L79869):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_long_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1366) · [LMX adapter: document.lm2:79854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79854) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_297d29de6700279b).

  <a id="reading-method-capi_297d29de6700279b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79907)

  **Call shape [`ncmpi_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79907):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_longlong(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1299) · [LMX adapter: document.lm2:79899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79899) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6f2d5b440d833dbf).

  <a id="reading-method-capi_6f2d5b440d833dbf"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L79914)

  **Call shape [`ncmpi_put_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L79914):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_longlong_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1301) · [LMX adapter: document.lm2:79899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79899) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0d0eff4854cbc32d).

  <a id="reading-method-capi_0d0eff4854cbc32d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79952)

  **Call shape [`ncmpi_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79952):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_schar(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1274) · [LMX adapter: document.lm2:79944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79944) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_63a2c00743fac2a0).

  <a id="reading-method-capi_63a2c00743fac2a0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L79959)

  **Call shape [`ncmpi_put_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L79959):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_schar_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1276) · [LMX adapter: document.lm2:79944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79944) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d8dfd3b0eb840719).

  <a id="reading-method-capi_d8dfd3b0eb840719"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L79997)

  **Call shape [`ncmpi_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L79997):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_short(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1279) · [LMX adapter: document.lm2:79989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79989) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8bacbccec4223b7a).

  <a id="reading-method-capi_8bacbccec4223b7a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L80004)

  **Call shape [`ncmpi_put_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L80004):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_short_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1281) · [LMX adapter: document.lm2:79989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79989) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7001dbba036310b4).

  <a id="reading-method-capi_7001dbba036310b4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L79126)

  **Call shape [`ncmpi_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L79126):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_text(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1269) · [LMX adapter: document.lm2:79118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79118) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_057c068b75107d86).

  <a id="reading-method-capi_057c068b75107d86"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L79133)

  **Call shape [`ncmpi_put_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L79133):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_text_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1271) · [LMX adapter: document.lm2:79118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79118) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b2c46e91eb1d68d5).

  <a id="reading-method-capi_b2c46e91eb1d68d5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80043)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80043):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_uchar(input_ncid input_varid input_op)
  ```

  <a id="worked-capi_cf4781082b156fa7"></a>
  **LMX example · `ncmpi_put_var_uchar`**

  Check whether `ncmpi_put_var_uchar` succeeded.

  ```lm2
  int:
      status := document.netcdf\pnetcdf\ncmpi_put_var_uchar(ncid varid op)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1346) · [LMX adapter: document.lm2:80034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80034) · [pnetcdf.h.in:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1349) · [LMX adapter: document.lm2:80034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80034)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cf4781082b156fa7).

  <a id="reading-method-capi_cf4781082b156fa7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L80050)

  **Call shape [`ncmpi_put_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L80050):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_uchar_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1351) · [LMX adapter: document.lm2:80034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80034) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bb8e1a90bc49ab0e).

  <a id="reading-method-capi_bb8e1a90bc49ab0e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80089)

  **Call shape [`ncmpi_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80089):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_uint(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1359) · [LMX adapter: document.lm2:80081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80081) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea684fac51b6d5e5).

  <a id="reading-method-capi_ea684fac51b6d5e5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L80096)

  **Call shape [`ncmpi_put_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L80096):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_uint_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1361) · [LMX adapter: document.lm2:80081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80081) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5f8d12c0afcb5115).

  <a id="reading-method-capi_5f8d12c0afcb5115"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80134)

  **Call shape [`ncmpi_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80134):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_ulonglong(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1369) · [LMX adapter: document.lm2:80126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80126) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_544cc366385f6b82).

  <a id="reading-method-capi_544cc366385f6b82"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L80141)

  **Call shape [`ncmpi_put_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L80141):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_ulonglong_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1371) · [LMX adapter: document.lm2:80126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80126) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8ac8dd88f6af4c0b).

  <a id="reading-method-capi_8ac8dd88f6af4c0b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80179)

  **Call shape [`ncmpi_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80179):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_ushort(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1354) · [LMX adapter: document.lm2:80171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80171) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7918f9e9f124dcd3).

  <a id="reading-method-capi_7918f9e9f124dcd3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_put_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L80186)

  **Call shape [`ncmpi_put_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L80186):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_var_ushort_all(input_ncid input_varid input_op)
  ```

  Source: [pnetcdf.h.in:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1356) · [LMX adapter: document.lm2:80171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80171) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e01078dc9561aa24).

  <a id="reading-method-capi_e01078dc9561aa24"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Variable-length data, caches and format interfaces

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op`, `datap` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `startp`, `countp`, `indexp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stridep`, `imapp` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |

- [`document.netcdf\ncrecput`](../../docs/core_catalog/bindings/document.lm2#L75780)

  **Result:** 0 for success, -1 for error.

  **Call shape [`ncrecput`](../../docs/core_catalog/bindings/document.lm2#L75780):**

  ```lm2
  document.netcdf\netcdf\ncrecput(input_ncid input_recnum input_datap)
  ```

  <a id="worked-capi_ff7c2f6b919d93f9"></a>
  **LMX example · `ncrecput`**

  Check whether `ncrecput` succeeded.

  ```lm2
  int:
      status := document.netcdf\netcdf\ncrecput(ncid recnum datap), succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dv2i.c:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1754)

  Source: [dv2i.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1738) · [netcdf.h:2154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2154) · [LMX adapter: document.lm2:75770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75770)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ff7c2f6b919d93f9).

  <a id="reading-method-capi_ff7c2f6b919d93f9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncvarput`](../../docs/core_catalog/bindings/document.lm2#L72056)

  **Result:** 0 for success or -1 for failure.

  **Call shape [`ncvarput`](../../docs/core_catalog/bindings/document.lm2#L72056):**

  ```lm2
  document.netcdf\netcdf\ncvarput(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dv2i.c:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1040)

  Source: [dv2i.c:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1024) · [netcdf.h:2121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2121) · [LMX adapter: document.lm2:72044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72044)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_94d1e29f5b1d09b7).

  <a id="reading-method-capi_94d1e29f5b1d09b7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncvarput1`](../../docs/core_catalog/bindings/document.lm2#L72089)

  **Result:** 0 for success or -1 for failure.

  **Call shape [`ncvarput1`](../../docs/core_catalog/bindings/document.lm2#L72089):**

  ```lm2
  document.netcdf\netcdf\ncvarput1(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dv2i.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-965)

  Source: [dv2i.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-950) · [netcdf.h:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2115) · [LMX adapter: document.lm2:72078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72078)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_39b1f2ce5d6fc5f9).

  <a id="reading-method-capi_39b1f2ce5d6fc5f9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncvarputg`](../../docs/core_catalog/bindings/document.lm2#L71984)

  **Result:** 0 for success or -1 for failure.

  **Call shape [`ncvarputg`](../../docs/core_catalog/bindings/document.lm2#L71984):**

  ```lm2
  document.netcdf\netcdf\ncvarputg(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dv2i.c:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1231)

  Source: [dv2i.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1213) · [netcdf.h:2137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2137) · [LMX adapter: document.lm2:71970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71970)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5eb529f3dbea9c4e).

  <a id="reading-method-capi_5eb529f3dbea9c4e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncvarputs`](../../docs/core_catalog/bindings/document.lm2#L72021)

  **Result:** 0 for success or -1 for failure.

  **Call shape [`ncvarputs`](../../docs/core_catalog/bindings/document.lm2#L72021):**

  ```lm2
  document.netcdf\netcdf\ncvarputs(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dv2i.c:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1125)

  Source: [dv2i.c:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1108) · [netcdf.h:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2129) · [LMX adapter: document.lm2:72008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72008)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7dee1f9aa8798747).

  <a id="reading-method-capi_7dee1f9aa8798747"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
