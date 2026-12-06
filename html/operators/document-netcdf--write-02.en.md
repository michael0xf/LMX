# Writing variables — 2

Writing variables — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L63547) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L72604) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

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

- [`document\netcdf\ncmpi_mput_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L82945)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_schar_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3669)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a9f29e00998a6370).

- [`document\netcdf\ncmpi_mput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L84858)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_short(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8a4d4d3bfb04c022).

- [`document\netcdf\ncmpi_mput_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L84868)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_short_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3687)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_87ef3e2b8a369ff9).

- [`document\netcdf\ncmpi_mput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L84396)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_text(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3656)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_19538546620be8c4).

- [`document\netcdf\ncmpi_mput_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L84406)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_text_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3660)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3983b3e718ed4cf0).

- [`document\netcdf\ncmpi_mput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L82494)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_uchar(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3674)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f08472c2514a660a).

- [`document\netcdf\ncmpi_mput_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L82504)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_uchar_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3678)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f322a7b70e6533c9).

- [`document\netcdf\ncmpi_mput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L85266)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_uint(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3710)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d44e339abbaf59dc).

- [`document\netcdf\ncmpi_mput_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L85276)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_uint_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3714)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f6da2c3f0d3b47cb).

- [`document\netcdf\ncmpi_mput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84330)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_ulonglong(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3755)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_868c60c9f080d45f).

- [`document\netcdf\ncmpi_mput_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84340)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_ulonglong_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3759)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56987289d30c062d).

- [`document\netcdf\ncmpi_mput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L85236)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_ushort(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3692)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_eaf432d41d40a8d3).

- [`document\netcdf\ncmpi_mput_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L85246)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_ushort_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3696)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fd07001a179628c8).

- [`document\netcdf\ncmpi_mput_varm`](../../docs/core_catalog/bindings/document.lm2#L84053)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3885)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9776b27cd16c31e0).

- [`document\netcdf\ncmpi_mput_varm_all`](../../docs/core_catalog/bindings/document.lm2#L84067)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3890)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a5b8e40ecf3bc565).

- [`document\netcdf\ncmpi_mput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L82903)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_double(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_587f1c68994c8b56).

- [`document\netcdf\ncmpi_mput_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L82915)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_double_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:4000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4000)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ab7e8e10fff2a44e).

- [`document\netcdf\ncmpi_mput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85366)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_float(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3984)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_70f72e76165d263d).

- [`document\netcdf\ncmpi_mput_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L85378)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_float_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3989)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f331564bf118b6f9).

- [`document\netcdf\ncmpi_mput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L85075)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_int(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3951)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_31351b4ec5cacdf5).

- [`document\netcdf\ncmpi_mput_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L85087)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_int_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3956)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_358702da1ca0531e).

- [`document\netcdf\ncmpi_mput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L82372)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_long(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3973)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_92f71bf46f0c3997).

- [`document\netcdf\ncmpi_mput_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L82384)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_long_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3978)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_292ba7dae49091fe).

- [`document\netcdf\ncmpi_mput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L85300)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_longlong(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:4006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4006)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cadef1f543f19733).

- [`document\netcdf\ncmpi_mput_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L85312)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_longlong_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:4011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4011)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09b3663767c592a7).

- [`document\netcdf\ncmpi_mput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L82684)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_schar(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3907)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed5682781b2743a1).

- [`document\netcdf\ncmpi_mput_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L82696)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_schar_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3912)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_45f1a647284f3227).

- [`document\netcdf\ncmpi_mput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L82867)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_short(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3929)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dbce94d4de85956d).

- [`document\netcdf\ncmpi_mput_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L82879)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_short_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3934)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2cb8b0f6405d7a14).

- [`document\netcdf\ncmpi_mput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L82462)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_text(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3896)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8330438a82e7e5ca).

- [`document\netcdf\ncmpi_mput_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L82474)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_text_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3901)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_17aff97e5c1a605a).

- [`document\netcdf\ncmpi_mput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L84892)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_uchar(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3918)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d3e45d0ea56a4232).

- [`document\netcdf\ncmpi_mput_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84904)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_uchar_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3923)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c08c1e016f1a9a85).

- [`document\netcdf\ncmpi_mput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L85429)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_uint(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3962)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_43752c4bc8082a11).

- [`document\netcdf\ncmpi_mput_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L85441)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_uint_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3967)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c25f4decb6929929).

- [`document\netcdf\ncmpi_mput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83584)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_ulonglong(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:4017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4017)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09f797d6874d3832).

- [`document\netcdf\ncmpi_mput_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L83596)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_ulonglong_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:4022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4022)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c2410401d930b053).

- [`document\netcdf\ncmpi_mput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L83653)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_ushort(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3940)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c86ce603c5d95800).

- [`document\netcdf\ncmpi_mput_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L83665)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_varm_ushort_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; imaps := input_imaps; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3945)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_27ae78f163a70846).

- [`document\netcdf\ncmpi_mput_vars`](../../docs/core_catalog/bindings/document.lm2#L84261)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3765)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9b7764d0ada3eb64).

- [`document\netcdf\ncmpi_mput_vars_all`](../../docs/core_catalog/bindings/document.lm2#L84274)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3771)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_af2addd42afa179c).

- [`document\netcdf\ncmpi_mput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L82649)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_double(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3858)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4cd24007d7bf5dc0).

- [`document\netcdf\ncmpi_mput_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L82660)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_double_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3862)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_95cb5167ccdd46e3).

- [`document\netcdf\ncmpi_mput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L83270)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_float(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3849)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_19c5ba812b079e6b).

- [`document\netcdf\ncmpi_mput_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L83281)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_float_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3853)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a38b787ee64cc5b9).

- [`document\netcdf\ncmpi_mput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L83459)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_int(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3822)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2c0719d38c8028a1).

- [`document\netcdf\ncmpi_mput_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L83470)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_int_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3826)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f85dea11038e4217).

- [`document\netcdf\ncmpi_mput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L83426)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_long(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3840)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9cc7bc0c66bdb5ba).

- [`document\netcdf\ncmpi_mput_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L83437)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_long_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3844)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5a86543c8689b44b).

- [`document\netcdf\ncmpi_mput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L83618)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_longlong(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3867)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cffa930754e6a332).

- [`document\netcdf\ncmpi_mput_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L83629)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_longlong_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3871)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_418ae03700381967).

- [`document\netcdf\ncmpi_mput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L84191)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_schar(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3786)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ba73169ecc01f423).

- [`document\netcdf\ncmpi_mput_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L84202)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_schar_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3790)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_68bc454c86f02620).

- [`document\netcdf\ncmpi_mput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L84428)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_short(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3804)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3519fa475cfe0c6f).

- [`document\netcdf\ncmpi_mput_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L84439)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_short_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3808)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3578d0e6c7282b8d).

- [`document\netcdf\ncmpi_mput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L85169)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_text(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3777)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7fc70d347c6bbebc).

- [`document\netcdf\ncmpi_mput_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L85180)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_text_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3781)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8605cc9708cbf303).

- [`document\netcdf\ncmpi_mput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L83333)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_uchar(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3795)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_67a527eea274b9fc).

- [`document\netcdf\ncmpi_mput_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L83344)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_uchar_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3799)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0abe896effbec7f0).

- [`document\netcdf\ncmpi_mput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L83717)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_uint(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3831)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3a040acdb38d3452).

- [`document\netcdf\ncmpi_mput_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L83728)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_uint_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3835)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2d2c8a9c4639eb7b).

- [`document\netcdf\ncmpi_mput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82556)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_ulonglong(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3876)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dd6e120bbe6f0709).

- [`document\netcdf\ncmpi_mput_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L82567)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_ulonglong_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3880)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2042b0d727453771).

- [`document\netcdf\ncmpi_mput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L82616)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_ushort(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3813)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_563b7c7999f60279).

- [`document\netcdf\ncmpi_mput_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L82627)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vars_ushort_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; strides := input_strides; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3817)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2f128ad8c80dd876).

- [`document\netcdf\ncmpi_put_vard`](../../docs/core_catalog/bindings/document.lm2#L72883)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vard(ncid := input_ncid; varid := input_varid; filetype := input_filetype; ip := input_ip; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09266ce868242a0a).

- [`document\netcdf\ncmpi_put_vard_all`](../../docs/core_catalog/bindings/document.lm2#L72893)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vard_all(ncid := input_ncid; varid := input_varid; filetype := input_filetype; ip := input_ip; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2336)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6bfb4fdf667f0047).

- [`document\netcdf\ncmpi_put_varn`](../../docs/core_catalog/bindings/document.lm2#L80519)

  Begin of {put,get}_varn{kind}

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2077) · [pnetcdf.h.in:2080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2080)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_394d6d1b0c9dc6fd).

- [`document\netcdf\ncmpi_put_varn_all`](../../docs/core_catalog/bindings/document.lm2#L80531)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_all(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2084)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0b16cffe46346000).

- [`document\netcdf\ncmpi_put_varn_double`](../../docs/core_catalog/bindings/document.lm2#L80861)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_double(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2143)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e61856bc1c3937d5).

- [`document\netcdf\ncmpi_put_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L80871)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_double_all(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2147)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_855220d833146e22).

- [`document\netcdf\ncmpi_put_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80229)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_float(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2134)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2efbe546fa87b39c).

- [`document\netcdf\ncmpi_put_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L80239)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_float_all(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cb6160b7187fff29).

- [`document\netcdf\ncmpi_put_varn_int`](../../docs/core_catalog/bindings/document.lm2#L80638)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_int(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2125)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7df598219ed1f3d5).

- [`document\netcdf\ncmpi_put_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L80648)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_int_all(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2129)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9a368516964c54ee).

- [`document\netcdf\ncmpi_put_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81537)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_long(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2191)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_661172691db38724).

- [`document\netcdf\ncmpi_put_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L81547)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_long_all(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f3aeca68eede7a10).

- [`document\netcdf\ncmpi_put_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81356)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_longlong(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2152)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_214805e92d8a0469).

- [`document\netcdf\ncmpi_put_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L81366)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_longlong_all(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4a5419eaca42cfd0).

- [`document\netcdf\ncmpi_put_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81597)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_schar(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2107)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8b8cea0d4fe896f4).

- [`document\netcdf\ncmpi_put_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L81607)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_schar_all(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2111)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0bb572bbbfbdb70b).

- [`document\netcdf\ncmpi_put_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80322)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_short(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2116)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0cc980f061720d0f).

- [`document\netcdf\ncmpi_put_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L80332)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_short_all(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2120)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e619b770245fa9f4).

- [`document\netcdf\ncmpi_put_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81243)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_text(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2098)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_87200fc1269ae1a1).

- [`document\netcdf\ncmpi_put_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L81253)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_text_all(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2102)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_accc4b344a31f5d7).

- [`document\netcdf\ncmpi_put_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80801)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_uchar(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2161) · [pnetcdf.h.in:2164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2164)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3c58c540225e671e).

- [`document\netcdf\ncmpi_put_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L80811)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_uchar_all(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2168)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0a97ec3d6179ac29).

- [`document\netcdf\ncmpi_put_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L80551)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_uint(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2182)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed33f564e6793b59).

- [`document\netcdf\ncmpi_put_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L80561)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_uint_all(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2186)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7ad6b24789cc13a5).

- [`document\netcdf\ncmpi_put_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81150)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_ulonglong(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2200)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c059a50422628606).

- [`document\netcdf\ncmpi_put_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L81160)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_ulonglong_all(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2204)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0603084e050b44a5).

- [`document\netcdf\ncmpi_put_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L81295)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_ushort(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2173)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_196d5ecfcdd4ae54).

- [`document\netcdf\ncmpi_put_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L81305)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varn_ushort_all(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2177)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_acc6256b24f9323b).

### One element

The index contains one coordinate for each variable dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document\netcdf\ncmpi_put_var1`](../../docs/core_catalog/bindings/document.lm2#L75998)

  Begin {put,get}_var1

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1068) · [pnetcdf.h.in:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1071)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_507e43c419d0e0a6).

- [`document\netcdf\ncmpi_put_var1_all`](../../docs/core_catalog/bindings/document.lm2#L76008)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_all(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1074)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9b3a9836a0bb0abe).

- [`document\netcdf\ncmpi_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L74346)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_double(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_97c3abcc708dfe37).

- [`document\netcdf\ncmpi_put_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L74354)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_double_all(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1116)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_72f95b144c046d12).

- [`document\netcdf\ncmpi_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L76635)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_float(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1106)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ee9bbf874ca9f832).

- [`document\netcdf\ncmpi_put_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L76643)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_float_all(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1109)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8a4e5693cd8f219).

- [`document\netcdf\ncmpi_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L78767)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_int(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9a3fdad40979aa7a).

- [`document\netcdf\ncmpi_put_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L78775)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_int_all(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1102)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c66f543bf80fa56f).

- [`document\netcdf\ncmpi_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L78456)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_long(ncid := input_ncid; varid := input_varid; start := input_start; ip := input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1207)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4b8a4061565cbb7a).

- [`document\netcdf\ncmpi_put_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L78464)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_long_all(ncid := input_ncid; varid := input_varid; start := input_start; ip := input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1210)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c0afe7e1f4485625).

- [`document\netcdf\ncmpi_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L77977)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_longlong(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1120)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3a2ae59eb64a967f).

- [`document\netcdf\ncmpi_put_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L77985)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_longlong_all(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1123)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1a66a63bd4ac8301).

- [`document\netcdf\ncmpi_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L75969)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_schar(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e3c76487ab12bb12).

- [`document\netcdf\ncmpi_put_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L75977)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_schar_all(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1088)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b10d4d027d89385f).

- [`document\netcdf\ncmpi_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L75195)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_short(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1092)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fa8dded5f39b6546).

- [`document\netcdf\ncmpi_put_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L75203)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_short_all(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1095)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_aaa63c83bedcd624).

- [`document\netcdf\ncmpi_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L75282)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_text(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1078)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_898e4f025d5400b0).

- [`document\netcdf\ncmpi_put_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L75290)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_text_all(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1081)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_502d9dd551a5e09f).

- [`document\netcdf\ncmpi_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L77051)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_uchar(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1183) · [pnetcdf.h.in:1186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1186)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cdc3ed8c77fbc5d7).

- [`document\netcdf\ncmpi_put_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L77059)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_uchar_all(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1189)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ec2ab1cf3220e7d4).

- [`document\netcdf\ncmpi_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L74667)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_uint(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1200)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_901c62ff611092d4).

- [`document\netcdf\ncmpi_put_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L74675)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_uint_all(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1203)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7a3bd95fb33658c5).

- [`document\netcdf\ncmpi_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73954)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; ip := input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1214)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_911a914081d019a4).

- [`document\netcdf\ncmpi_put_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L73962)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_ulonglong_all(ncid := input_ncid; varid := input_varid; start := input_start; ip := input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1217)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bd553e8016b0b986).

- [`document\netcdf\ncmpi_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L73430)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_ushort(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1193)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_47a857fd9d08933b).

- [`document\netcdf\ncmpi_put_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L73438)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var1_ushort_all(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1196)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0a7788ea5c8e92b7).

### Rectangular blocks

start specifies the origin; count gives the number of elements along each axis.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `count` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document\netcdf\ncmpi_put_vara`](../../docs/core_catalog/bindings/document.lm2#L78062)

  Begin {put,get}_vara

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1401) · [pnetcdf.h.in:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1404)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a92beb1f2b86ad46).

- [`document\netcdf\ncmpi_put_vara_all`](../../docs/core_catalog/bindings/document.lm2#L78073)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1408)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5ecc8db25246d36f).

- [`document\netcdf\ncmpi_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L73315)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1449)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_53d8b7a08dfb43ec).

- [`document\netcdf\ncmpi_put_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L73324)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_double_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1452)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_61c380eb019e8d2d).

- [`document\netcdf\ncmpi_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L73486)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1441)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a1057395f99ba86d).

- [`document\netcdf\ncmpi_put_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L73495)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_float_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1445)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5e068f6d7e84058d).

- [`document\netcdf\ncmpi_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L74814)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1434)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e2056e057f5f34e1).

- [`document\netcdf\ncmpi_put_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L74823)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_int_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1437)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e6f70baa660eda95).

- [`document\netcdf\ncmpi_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L77855)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1545)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_907d55e218922994).

- [`document\netcdf\ncmpi_put_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L77864)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_long_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1548)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_af5acfdd4272ec88).

- [`document\netcdf\ncmpi_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L77882)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1456)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9baf7c261d5fbb47).

- [`document\netcdf\ncmpi_put_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L77891)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_longlong_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1459)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ee510775a2818515).

- [`document\netcdf\ncmpi_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L73139)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1420)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_12a2c5552f61d55e).

- [`document\netcdf\ncmpi_put_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L73148)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_schar_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1423)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_791bbb4de38de7c3).

- [`document\netcdf\ncmpi_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L73980)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1427)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2a47e0154587cbea).

- [`document\netcdf\ncmpi_put_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L73989)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_short_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c3e41c87752ee017).

- [`document\netcdf\ncmpi_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L74983)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1413)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_31bde62c0463f69f).

- [`document\netcdf\ncmpi_put_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L74992)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_text_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1416)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8919ca3562b123d).

- [`document\netcdf\ncmpi_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L78609)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1521) · [pnetcdf.h.in:1524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1524)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_43e553dd2754f141).

- [`document\netcdf\ncmpi_put_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L78618)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_uchar_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1527)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_85821cf86a31494f).

- [`document\netcdf\ncmpi_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L73405)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1538)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09342850f0bd0dc0).

- [`document\netcdf\ncmpi_put_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L73414)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_uint_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1541)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8c5953965416483b).

- [`document\netcdf\ncmpi_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77701)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1552)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d965ab7ff2ff927e).

- [`document\netcdf\ncmpi_put_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L77710)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_ulonglong_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1555)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a71448af1a2f10bf).

- [`document\netcdf\ncmpi_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L77219)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1531)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_92921ae311235386).

- [`document\netcdf\ncmpi_put_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L77228)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vara_ushort_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1534)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ccc0aa8ebbd7f0aa).

### Strided blocks

stride selects the distance between adjacent elements along each file dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `count` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stride` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document\netcdf\ncmpi_put_vars`](../../docs/core_catalog/bindings/document.lm2#L77949)

  Begin {put,get}_vars

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1597) · [pnetcdf.h.in:1600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1600)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_38539cb1bc11d3c3).

- [`document\netcdf\ncmpi_put_vars_all`](../../docs/core_catalog/bindings/document.lm2#L77961)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1604)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_051d96e78b654e43).

- [`document\netcdf\ncmpi_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L73188)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1654)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0d4c71c86b79172e).

- [`document\netcdf\ncmpi_put_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L73198)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_double_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1658)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_25b56b8c79ea82b6).

- [`document\netcdf\ncmpi_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L74695)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1645)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_793b5c6006bd1284).

- [`document\netcdf\ncmpi_put_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L74705)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_float_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1649)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_baf2c70abacb4d4d).

- [`document\netcdf\ncmpi_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L77024)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1636)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5052431151e19a8b).

- [`document\netcdf\ncmpi_put_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L77034)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_int_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1640)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_25e2e972eb1430ef).

- [`document\netcdf\ncmpi_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L75910)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1764)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2c18580850005588).

- [`document\netcdf\ncmpi_put_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L75920)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_long_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1768)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_020e646cb7d0e578).

- [`document\netcdf\ncmpi_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L78131)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1663)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bba739cd719cb3a2).

- [`document\netcdf\ncmpi_put_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L78141)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_longlong_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1667)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_223d7b0778498ed4).

- [`document\netcdf\ncmpi_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L75712)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1618)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f625f0fe6122d239).

- [`document\netcdf\ncmpi_put_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L75722)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_schar_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1622)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_814dc80be39a0bb5).

- [`document\netcdf\ncmpi_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L78638)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1627)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e0feb2bddfae2d6f).

- [`document\netcdf\ncmpi_put_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L78648)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_short_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1631)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c0ce78ad755912a8).

- [`document\netcdf\ncmpi_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L75880)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1609)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7eacf3f1ade9bc28).

- [`document\netcdf\ncmpi_put_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L75890)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_text_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1613)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0541566737421800).

- [`document\netcdf\ncmpi_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L73790)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1734) · [pnetcdf.h.in:1737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1737)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_208b6d39e80cdcf7).

- [`document\netcdf\ncmpi_put_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L73800)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_uchar_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1741)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8fb0e470bc68d3e).

- [`document\netcdf\ncmpi_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L74515)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1755)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bdf95377f7f67750).

- [`document\netcdf\ncmpi_put_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L74525)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_uint_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1759)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_026cc56a2a627de2).

- [`document\netcdf\ncmpi_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74955)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1773)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b815198284e2e7b9).

- [`document\netcdf\ncmpi_put_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L74965)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_ulonglong_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1777)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a88d1b9c60baf763).

- [`document\netcdf\ncmpi_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L74485)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1746)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a200b3e20c39977c).

- [`document\netcdf\ncmpi_put_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L74495)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_vars_ushort_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1750)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fc0f24a7799910a7).

### Mapping a block in memory

imap specifies per-axis element spacing in memory, separately from file strides.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `count` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stride`, `imap` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document\netcdf\ncmpi_put_varm`](../../docs/core_catalog/bindings/document.lm2#L77463)

  Begin {put,get}_varm

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1830) · [pnetcdf.h.in:1833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1833)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_70e8f375a2619d63).

- [`document\netcdf\ncmpi_put_varm_all`](../../docs/core_catalog/bindings/document.lm2#L77476)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1838)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1e86c69fbb473784).

- [`document\netcdf\ncmpi_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L73758)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1889)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8a35342eb66f068d).

- [`document\netcdf\ncmpi_put_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L73769)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_double_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1893)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5e47072a09f796ae).

- [`document\netcdf\ncmpi_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L73547)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1880)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6fa32504fdc1e7e8).

- [`document\netcdf\ncmpi_put_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L73558)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_float_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1884)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_89acc4a6c4c39b03).

- [`document\netcdf\ncmpi_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L77534)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1871)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c31f731adae763c7).

- [`document\netcdf\ncmpi_put_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L77545)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_int_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1875)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fe1ef525375e388b).

- [`document\netcdf\ncmpi_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L73725)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2011)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_00a36d6519e4e74d).

- [`document\netcdf\ncmpi_put_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L73736)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_long_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2015)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_33e5848bfdcbfd11).

- [`document\netcdf\ncmpi_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L75681)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1898)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e29cd8a1d2ff2726).

- [`document\netcdf\ncmpi_put_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L75692)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_longlong_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1902)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dd9b583a007b60e1).

- [`document\netcdf\ncmpi_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L75791)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1853)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6db4c5ea456816d2).

- [`document\netcdf\ncmpi_put_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L75802)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_schar_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1857)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bc5143c7cc6b077d).

- [`document\netcdf\ncmpi_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L77826)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1862)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e35a084d3c4a0364).

- [`document\netcdf\ncmpi_put_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L77837)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_short_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1866)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bd4215674ac0491f).

- [`document\netcdf\ncmpi_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L74247)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1844)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7f27710f9f0262d1).

- [`document\netcdf\ncmpi_put_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L74258)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_text_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1848)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b6ca24764b56ee24).

- [`document\netcdf\ncmpi_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L74785)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1981) · [pnetcdf.h.in:1984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1984)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4b4bfb7bbe6e8037).

- [`document\netcdf\ncmpi_put_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L74796)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_uchar_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1988)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_560d06174867c5cc).

- [`document\netcdf\ncmpi_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L77913)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2002)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c322768a385c0c9e).

- [`document\netcdf\ncmpi_put_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L77924)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_uint_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2006)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1c34c0a2a9a226ee).

- [`document\netcdf\ncmpi_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L76553)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2020)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c4ea836cb07290a5).

- [`document\netcdf\ncmpi_put_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L76564)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_ulonglong_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2024)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1c5e23f0cd3c8f6e).

- [`document\netcdf\ncmpi_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L73927)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1993)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3f7d153144a4f532).

- [`document\netcdf\ncmpi_put_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L73938)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_varm_ushort_all(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7bb2ef0812c9b579).

### Whole variables

PnetCDF _all variants are collective; iget/iput return requests for later completion.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document\netcdf\ncmpi_put_var`](../../docs/core_catalog/bindings/document.lm2#L79984)

  Begin {put,get}_var

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var(ncid := input_ncid; varid := input_varid; op := input_op; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1258) · [pnetcdf.h.in:1261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1261)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b90618c8b54d3f91).

- [`document\netcdf\ncmpi_put_var_all`](../../docs/core_catalog/bindings/document.lm2#L79993)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_all(ncid := input_ncid; varid := input_varid; op := input_op; bufcount := input_bufcount; buftype := input_buftype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1265)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fce69fc0fcc788fc).

- [`document\netcdf\ncmpi_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L79482)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_double(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1294)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_da2cf57641af7097).

- [`document\netcdf\ncmpi_put_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L79489)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_double_all(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1296)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_118b6b9cf965fdf9).

- [`document\netcdf\ncmpi_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L79527)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_float(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1289)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c57c73e0743e8c17).

- [`document\netcdf\ncmpi_put_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L79534)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_float_all(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1291)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a0e08ceef3f8d9ef).

- [`document\netcdf\ncmpi_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L79572)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_int(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1284)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6d63999064d9ee71).

- [`document\netcdf\ncmpi_put_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L79579)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_int_all(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6f9c0237ba1dc5c6).

- [`document\netcdf\ncmpi_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L79617)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_long(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1364)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f61376aaa41f16dc).

- [`document\netcdf\ncmpi_put_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L79624)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_long_all(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1366)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_297d29de6700279b).

- [`document\netcdf\ncmpi_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79662)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_longlong(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1299)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6f2d5b440d833dbf).

- [`document\netcdf\ncmpi_put_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L79669)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_longlong_all(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1301)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0d0eff4854cbc32d).

- [`document\netcdf\ncmpi_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79752)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_schar(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1274)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_63a2c00743fac2a0).

- [`document\netcdf\ncmpi_put_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L79759)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_schar_all(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1276)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d8dfd3b0eb840719).

- [`document\netcdf\ncmpi_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L79707)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_short(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1279)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8bacbccec4223b7a).

- [`document\netcdf\ncmpi_put_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L79714)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_short_all(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1281)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7001dbba036310b4).

- [`document\netcdf\ncmpi_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L79257)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_text(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1269)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_057c068b75107d86).

- [`document\netcdf\ncmpi_put_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L79264)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_text_all(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1271)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b2c46e91eb1d68d5).

- [`document\netcdf\ncmpi_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L79798)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_uchar(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1346) · [pnetcdf.h.in:1349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1349)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cf4781082b156fa7).

- [`document\netcdf\ncmpi_put_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L79805)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_uchar_all(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1351)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bb8e1a90bc49ab0e).

- [`document\netcdf\ncmpi_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L79844)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_uint(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1359)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea684fac51b6d5e5).

- [`document\netcdf\ncmpi_put_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L79851)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_uint_all(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1361)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5f8d12c0afcb5115).

- [`document\netcdf\ncmpi_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L79913)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_ulonglong(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1369)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_544cc366385f6b82).

- [`document\netcdf\ncmpi_put_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L79920)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_ulonglong_all(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1371)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8ac8dd88f6af4c0b).

- [`document\netcdf\ncmpi_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L79958)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_ushort(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1354)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7918f9e9f124dcd3).

- [`document\netcdf\ncmpi_put_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L79965)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_var_ushort_all(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1356)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e01078dc9561aa24).

### Variable-length data, caches and format interfaces

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op`, `datap` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `startp`, `countp`, `indexp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stridep`, `imapp` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |

- [`document\netcdf\ncrecput`](../../docs/core_catalog/bindings/document.lm2#L65048)

  **Result:** 0 for success, -1 for error.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncrecput(ncid := input_ncid; recnum := input_recnum; datap := input_datap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dv2i.c:1738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1738) · [netcdf.h:2154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2154)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ff7c2f6b919d93f9).

- [`document\netcdf\ncvarput`](../../docs/core_catalog/bindings/document.lm2#L66958)

  **Result:** 0 for success or -1 for failure.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncvarput(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dv2i.c:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1024) · [netcdf.h:2121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2121)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_94d1e29f5b1d09b7).

- [`document\netcdf\ncvarput1`](../../docs/core_catalog/bindings/document.lm2#L66895)

  **Result:** 0 for success or -1 for failure.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncvarput1(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dv2i.c:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L950) · [netcdf.h:2115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2115)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_39b1f2ce5d6fc5f9).

- [`document\netcdf\ncvarputg`](../../docs/core_catalog/bindings/document.lm2#L66918)

  **Result:** 0 for success or -1 for failure.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncvarputg(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dv2i.c:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1213) · [netcdf.h:2137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2137)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5eb529f3dbea9c4e).

- [`document\netcdf\ncvarputs`](../../docs/core_catalog/bindings/document.lm2#L66939)

  **Result:** 0 for success or -1 for failure.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncvarputs(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dv2i.c:1108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1108) · [netcdf.h:2129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2129)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7dee1f9aa8798747).

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
