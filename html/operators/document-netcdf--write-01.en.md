# Writing variables — 1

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
| `num`, `starts`, `varids`, `counts` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcounts`, `datatypes`, `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\ncmpi_bput_varn`](../../docs/core_catalog/bindings/document.lm2#L81094)

  Begin of nonblocking bput_varn{kind}

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3401) · [pnetcdf.h.in:3404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3404)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d489a3f3f8bb477c).

- [`document\netcdf\ncmpi_bput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81662)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_double(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3434)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9c086d2c4d853405).

- [`document\netcdf\ncmpi_bput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80769)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_float(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3429)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c014020c2c7620ec).

- [`document\netcdf\ncmpi_bput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81182)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_int(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3424)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d905af63014756ee).

- [`document\netcdf\ncmpi_bput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L80703)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_long(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3463)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7fe2a42d4c487279).

- [`document\netcdf\ncmpi_bput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81695)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_longlong(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3439)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_64f453586dacbf43).

- [`document\netcdf\ncmpi_bput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81629)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_schar(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7ae2e392406aeed1).

- [`document\netcdf\ncmpi_bput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80291)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_short(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3419)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5a54203c205d7000).

- [`document\netcdf\ncmpi_bput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81056)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_text(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3409)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c4ae8332206fcd2d).

- [`document\netcdf\ncmpi_bput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80584)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_uchar(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3445) · [pnetcdf.h.in:3448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3448)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_81893032d9402dcc).

- [`document\netcdf\ncmpi_bput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81454)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_uint(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3458)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_783ce3aa1892fa46).

- [`document\netcdf\ncmpi_bput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80670)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_ulonglong(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3468)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_aac5faca08c156a5).

- [`document\netcdf\ncmpi_bput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80736)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_ushort(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3453)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_aa88babd117fec23).

- [`document\netcdf\ncmpi_iput_varn`](../../docs/core_catalog/bindings/document.lm2#L81108)

  Begin of nonblocking {iput,iget}_varn{kind}

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3255) · [pnetcdf.h.in:3258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3258)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ca23d5acce988e8c).

- [`document\netcdf\ncmpi_iput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81673)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_double(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3293)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c5ff7eac7031f2ba).

- [`document\netcdf\ncmpi_iput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80780)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_float(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3288)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d8d9a6a710a8cc91).

- [`document\netcdf\ncmpi_iput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81193)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_int(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3283)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1c150a1c02d3125e).

- [`document\netcdf\ncmpi_iput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L80714)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_long(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3322)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0771494c9081926b).

- [`document\netcdf\ncmpi_iput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81706)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_longlong(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6b4c198ed06fb82d).

- [`document\netcdf\ncmpi_iput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81640)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_schar(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3273)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_db1d7acf14896c7d).

- [`document\netcdf\ncmpi_iput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80302)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_short(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3278)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_261a3a42a1b6b0d4).

- [`document\netcdf\ncmpi_iput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81067)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_text(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3268)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_44d0820f30926459).

- [`document\netcdf\ncmpi_iput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80596)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_uchar(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3304) · [pnetcdf.h.in:3307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3307)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_58b33d86e362f18c).

- [`document\netcdf\ncmpi_iput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81465)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_uint(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3317)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_47818c2057219698).

- [`document\netcdf\ncmpi_iput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80681)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_ulonglong(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3327)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8991e283b28fad1).

- [`document\netcdf\ncmpi_iput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80747)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_ushort(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3312)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_620b7342745f272d).

- [`document\netcdf\ncmpi_mput_var`](../../docs/core_catalog/bindings/document.lm2#L86170)

  skip all mput/mget APIs as Fortran cannot handle array of buffers

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3479) · [pnetcdf.h.in:3482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3482)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5bd5328a709ce3f8).

- [`document\netcdf\ncmpi_mput_var1`](../../docs/core_catalog/bindings/document.lm2#L84986)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3553)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b1ec5bb6578e2102).

- [`document\netcdf\ncmpi_mput_var1_all`](../../docs/core_catalog/bindings/document.lm2#L84997)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3557)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_29039778508dcdce).

- [`document\netcdf\ncmpi_mput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L82834)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_double(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3625)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6ccc3eac32ec02a1).

- [`document\netcdf\ncmpi_mput_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L82843)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_double_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3628)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e29ecdca9278d953).

- [`document\netcdf\ncmpi_mput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L84712)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_float(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3618)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_047179a3394e4fa3).

- [`document\netcdf\ncmpi_mput_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L84721)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_float_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3621)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d8b474916c3d9e47).

- [`document\netcdf\ncmpi_mput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L83086)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_int(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3597)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d7812b94c1fe4c7d).

- [`document\netcdf\ncmpi_mput_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L83095)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_int_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3600)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5c78998e3a32efef).

- [`document\netcdf\ncmpi_mput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L85042)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_long(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3611)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2dca88be62e59e28).

- [`document\netcdf\ncmpi_mput_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L85051)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_long_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3d214542fac561ae).

- [`document\netcdf\ncmpi_mput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L83953)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_longlong(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3632)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5fb26715c98c84ad).

- [`document\netcdf\ncmpi_mput_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L83962)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_longlong_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3635)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b954087e6cec09b7).

- [`document\netcdf\ncmpi_mput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L83926)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_schar(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3569)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c49a2ae9e11f5988).

- [`document\netcdf\ncmpi_mput_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L83935)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_schar_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3572)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d3cc024f1d24a0ba).

- [`document\netcdf\ncmpi_mput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L83518)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_short(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3583)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f4675bd1cae52378).

- [`document\netcdf\ncmpi_mput_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L83527)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_short_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3586)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4ee7b4edc2cccbee).

- [`document\netcdf\ncmpi_mput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L83746)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_text(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3562)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6121ce1624ebd00d).

- [`document\netcdf\ncmpi_mput_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L83755)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_text_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3565)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4e87946d5949e3cb).

- [`document\netcdf\ncmpi_mput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L84457)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uchar(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5591b6a446a12a04).

- [`document\netcdf\ncmpi_mput_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84466)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uchar_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3579)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f5c63ff4258e41a8).

- [`document\netcdf\ncmpi_mput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L85015)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uint(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3604)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_40c29cafc6ff46f1).

- [`document\netcdf\ncmpi_mput_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L85024)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uint_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3607)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e97c9eb0a22e609b).

- [`document\netcdf\ncmpi_mput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83899)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ulonglong(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3639)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bb608f75ecf136f6).

- [`document\netcdf\ncmpi_mput_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L83908)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ulonglong_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3642)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_87e5622189b3f798).

- [`document\netcdf\ncmpi_mput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L83872)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ushort(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3590)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_806b2f9e577744e6).

- [`document\netcdf\ncmpi_mput_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L83881)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ushort_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3593)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_86f7aaf380ae2f42).

- [`document\netcdf\ncmpi_mput_var_all`](../../docs/core_catalog/bindings/document.lm2#L86180)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3486)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_be85d52947ce11f4).

- [`document\netcdf\ncmpi_mput_var_double`](../../docs/core_catalog/bindings/document.lm2#L85631)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_double(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3536)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_27a3fd26a13c4471).

- [`document\netcdf\ncmpi_mput_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L85639)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_double_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3538)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56325266dff6a566).

- [`document\netcdf\ncmpi_mput_var_float`](../../docs/core_catalog/bindings/document.lm2#L85655)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_float(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3531)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b427e7f9c9a6acf5).

- [`document\netcdf\ncmpi_mput_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L85663)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_float_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3533)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7d6de66e1037f8ca).

- [`document\netcdf\ncmpi_mput_var_int`](../../docs/core_catalog/bindings/document.lm2#L85727)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_int(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3516)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a9191ae210bf2798).

- [`document\netcdf\ncmpi_mput_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L85735)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_int_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3518)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3881825fe64f4b7f).

- [`document\netcdf\ncmpi_mput_var_long`](../../docs/core_catalog/bindings/document.lm2#L85775)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_long(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3526)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ee9708e2c7aa0faf).

- [`document\netcdf\ncmpi_mput_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L85783)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_long_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3528)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ab378e11f8fa7604).

- [`document\netcdf\ncmpi_mput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L85823)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_longlong(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3541)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0e1302ba884922d2).

- [`document\netcdf\ncmpi_mput_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L85831)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_longlong_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3543)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0f99a1b1b54bb835).

- [`document\netcdf\ncmpi_mput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L85919)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_schar(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3495)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_120135ff0240f097).

- [`document\netcdf\ncmpi_mput_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L85927)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_schar_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3497)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5eca4c1663e70361).

- [`document\netcdf\ncmpi_mput_var_short`](../../docs/core_catalog/bindings/document.lm2#L85847)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_short(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3505)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cd5f09e65b682db5).

- [`document\netcdf\ncmpi_mput_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L85855)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_short_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3507)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ffafb57306d9ccbd).

- [`document\netcdf\ncmpi_mput_var_text`](../../docs/core_catalog/bindings/document.lm2#L85583)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_text(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3490)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed513f3a1a9ddfc6).

- [`document\netcdf\ncmpi_mput_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L85591)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_text_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3492)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a5df81223e49c69d).

- [`document\netcdf\ncmpi_mput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L85967)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uchar(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3500)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_caefc7ebec2d866b).

- [`document\netcdf\ncmpi_mput_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L85975)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uchar_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3502)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_67d3959dfe33c4f0).

- [`document\netcdf\ncmpi_mput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L86015)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uint(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3521)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dbe40954e08404f9).

- [`document\netcdf\ncmpi_mput_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L86023)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uint_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3523)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f4f9bf8f37cba5dd).

- [`document\netcdf\ncmpi_mput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86039)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ulonglong(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3546)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3b194bb6756ac14e).

- [`document\netcdf\ncmpi_mput_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86047)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ulonglong_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3549)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a71314a91d1af58e).

- [`document\netcdf\ncmpi_mput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L86111)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ushort(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3510)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c21d5057ee8891c5).

- [`document\netcdf\ncmpi_mput_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L86119)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ushort_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3512)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e2924ceb34ed2495).

- [`document\netcdf\ncmpi_mput_vara`](../../docs/core_catalog/bindings/document.lm2#L84157)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3647)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7b5734aaf96e4c8b).

- [`document\netcdf\ncmpi_mput_vara_all`](../../docs/core_catalog/bindings/document.lm2#L84169)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3651)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_be8571905251b77b).

- [`document\netcdf\ncmpi_mput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L83301)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_double(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3737)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5ed373b6f62bd2d4).

- [`document\netcdf\ncmpi_mput_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L83311)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_double_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3741)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cc6f85240548d50e).

- [`document\netcdf\ncmpi_mput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L85137)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_float(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3728)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_425357da1b815113).

- [`document\netcdf\ncmpi_mput_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L85147)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_float_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3732)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c97288c53a592b37).

- [`document\netcdf\ncmpi_mput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L84684)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_int(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3701)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_022e27cad8f3e3a6).

- [`document\netcdf\ncmpi_mput_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L84694)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_int_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3705)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2922e1089722c0e2).

- [`document\netcdf\ncmpi_mput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L85533)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_long(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3719)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a96c78737da3d21c).

- [`document\netcdf\ncmpi_mput_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L85543)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_long_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3723)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56a2e72f2fdf3519).

- [`document\netcdf\ncmpi_mput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L83685)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_longlong(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3746)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0a264825965e6993).

- [`document\netcdf\ncmpi_mput_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L83695)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_longlong_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3750)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8237a09ce5972cf5).

- [`document\netcdf\ncmpi_mput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L82935)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_schar(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3665)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a7fd8a90bd957d88).

### One element

The index contains one coordinate for each variable dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `indexp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\nc_put_var1`](../../docs/core_catalog/bindings/document.lm2#L67340)

  Write one value.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L904) · [netcdf.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L906)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0e65af8e3e8bb5d8).

- [`document\netcdf\nc_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L69175)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_double(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1330)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_26c7b209d53cd3a6).

- [`document\netcdf\nc_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L69233)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_float(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1324)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0f3fb3be19ae7fba).

- [`document\netcdf\nc_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L68694)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_int(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1312)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7a60a4a0c99ebb1a).

- [`document\netcdf\nc_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L68926)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_long(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1318)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_79325b498fb649ac).

- [`document\netcdf\nc_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L68634)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_longlong(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1352)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f36296f0dde88893).

- [`document\netcdf\nc_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L68576)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_schar(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1296)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_72469a1f8411edef).

- [`document\netcdf\nc_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L68894)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_short(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1304)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9d02c41003ebfc26).

- [`document\netcdf\nc_put_var1_string`](../../docs/core_catalog/bindings/document.lm2#L69249)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_string(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1368)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e498384723b9fabe).

- [`document\netcdf\nc_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L68270)

  Begin {put,get}_var1

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_text(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1279) · [netcdf.h:1282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1282)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7ef2193a767e418f).

- [`document\netcdf\nc_put_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L67400)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_ubyte(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1909)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ad25bf415c38d35c).

- [`document\netcdf\nc_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L67408)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_uchar(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1288)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c44ce604ae02b3f0).

- [`document\netcdf\nc_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L68910)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_uint(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1344)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fd5505d3f5ae778d).

- [`document\netcdf\nc_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L68151)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_ulonglong(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1360)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_167dbf546830a2aa).

- [`document\netcdf\nc_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L68086)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_ushort(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1336)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1be12ab7e20fbbab).

- [`document\netcdf\ncmpi_bput_var1`](../../docs/core_catalog/bindings/document.lm2#L76063)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2437)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_51a115799f68939a).

- [`document\netcdf\ncmpi_bput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L75760)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_double(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2461)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_021cb39af5fb1ccb).

- [`document\netcdf\ncmpi_bput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L77276)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_float(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2457)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fb684facb21d822c).

- [`document\netcdf\ncmpi_bput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L73342)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_int(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2453)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d56dd4ed6e651ce1).

- [`document\netcdf\ncmpi_bput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L77099)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_long(ncid := input_ncid; varid := input_varid; start := input_start; ip := input_ip; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2524)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8b225f0e9ba32de2).

- [`document\netcdf\ncmpi_bput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L76204)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_longlong(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2465)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3ae284f816cd1391).

- [`document\netcdf\ncmpi_bput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L73618)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_schar(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2445)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1f1959a41ff1778c).

- [`document\netcdf\ncmpi_bput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L73876)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_short(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2449)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d6a295b4e936b586).

- [`document\netcdf\ncmpi_bput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L73849)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_text(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2441)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4cbfe2c7b99d06fc).

- [`document\netcdf\ncmpi_bput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L77596)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_uchar(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2512)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ad74cf63ecd011c8).

- [`document\netcdf\ncmpi_bput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L76155)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_uint(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2520)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ab256124765df0a3).

- [`document\netcdf\ncmpi_bput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77624)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2528)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_68b8994c75aad0b1).

- [`document\netcdf\ncmpi_bput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L75104)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_ushort(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2516)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d84ab7267d226bb6).

- [`document\netcdf\ncmpi_iput_var1`](../../docs/core_catalog/bindings/document.lm2#L76075)

  Begin {iput,iget,bput}_var1

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2369) · [pnetcdf.h.in:2372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2372)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4dbe572680b2dcd9).

- [`document\netcdf\ncmpi_iput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L75769)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_double(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2397)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_46de9dc137341655).

- [`document\netcdf\ncmpi_iput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L77285)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_float(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2393)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_049fc9ac1a690695).

- [`document\netcdf\ncmpi_iput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L73351)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_int(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2389)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9db224411a5cc374).

- [`document\netcdf\ncmpi_iput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L77108)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_long(ncid := input_ncid; varid := input_varid; start := input_start; ip := input_ip; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2484)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ff1779ab906bf0e2).

- [`document\netcdf\ncmpi_iput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L76213)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_longlong(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2401)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_437285a9aca35ebe).

- [`document\netcdf\ncmpi_iput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L73627)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_schar(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2381)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c4f5f57d04c778f3).

- [`document\netcdf\ncmpi_iput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L73885)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_short(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2385)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_deaa57d098ca5c51).

- [`document\netcdf\ncmpi_iput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L73858)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_text(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2377)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8870a47df253e8b).

- [`document\netcdf\ncmpi_iput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L77606)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_uchar(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2469) · [pnetcdf.h.in:2472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2472)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e055cbd3e81e8f16).

- [`document\netcdf\ncmpi_iput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L76164)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_uint(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2480)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d1c69b60249d319f).

- [`document\netcdf\ncmpi_iput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77633)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2488)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3e214239e5956670).

- [`document\netcdf\ncmpi_iput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L75113)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_ushort(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2476)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d191781d86c422e2).

### Rectangular blocks

start specifies the origin; count gives the number of elements along each axis.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op`, `value` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `count`, `startp`, `countp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\NC_RO_put_vara`](../../docs/core_catalog/bindings/document.lm2#L68878)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_RO_put_vara(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; value := input_value; arg6 := input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_dispatch.h.in:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2a9b435e0f2014c0).

- [`document\netcdf\nc_put_vara`](../../docs/core_catalog/bindings/document.lm2#L67445)

  Write an array of values.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L913) · [netcdf.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L915)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c839cd27849faf59).

- [`document\netcdf\nc_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L68986)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_double(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1435)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_db39e07f68c68dfa).

- [`document\netcdf\nc_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L68253)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_float(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1427)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2879f84372d9381a).

- [`document\netcdf\nc_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L67426)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_int(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1411)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_41e96f4e4d6a1f0c).

- [`document\netcdf\nc_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L68444)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_long(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1419)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_37698ac5061b2777).

- [`document\netcdf\nc_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L68502)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_longlong(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1459)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_bdcb7fab8a1299e1).

- [`document\netcdf\nc_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L67323)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_schar(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1395)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_580e5594aefd24d9).

- [`document\netcdf\nc_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L69057)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_short(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1403)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_04cf3ef355159d95).

- [`document\netcdf\nc_put_vara_string`](../../docs/core_catalog/bindings/document.lm2#L69159)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_string(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1475)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_07f58ba0a17c0142).

- [`document\netcdf\nc_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L67717)

  Begin {put,get}_vara

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_text(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1376) · [netcdf.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1379)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e759c4be5d2e7508).

- [`document\netcdf\nc_put_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L68126)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_ubyte(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1915)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_63fc7bedf91e7e6d).

- [`document\netcdf\nc_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L68135)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_uchar(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1387)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7456a781804fc3fe).

- [`document\netcdf\nc_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L67493)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_uint(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1451)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e79a39c52e3c98a4).

- [`document\netcdf\nc_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L68402)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_ulonglong(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1467)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_16f535464358e122).

- [`document\netcdf\nc_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L67554)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_ushort(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1443)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3c567c40cf6750d0).

- [`document\netcdf\ncmpi_bput_vara`](../../docs/core_catalog/bindings/document.lm2#L76667)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2735)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ca7a8b9c1f8f829).

- [`document\netcdf\ncmpi_bput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L76352)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2760)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fe6178f3366f5f94).

- [`document\netcdf\ncmpi_bput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L74374)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2756)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8e02ec5f3a07220).

- [`document\netcdf\ncmpi_bput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L75493)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2752)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f976fe3ceda9f68e).

- [`document\netcdf\ncmpi_bput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L74455)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2824)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dccddb57c7b3892e).

- [`document\netcdf\ncmpi_bput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L75577)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2764)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6c5340f1a4ecd6e4).

- [`document\netcdf\ncmpi_bput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L78406)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2740)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_df6cffa322f78176).

- [`document\netcdf\ncmpi_bput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L78668)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2748)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a491cc9affebf042).

- [`document\netcdf\ncmpi_bput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L76700)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2744)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_17ec7d33e3de1475).

- [`document\netcdf\ncmpi_bput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L73820)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2812)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_37df0793dba63f20).

- [`document\netcdf\ncmpi_bput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L74031)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2820)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_01b4f6891d726aef).

- [`document\netcdf\ncmpi_bput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74302)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2828)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0e849d8fad15bba3).

- [`document\netcdf\ncmpi_bput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L76827)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2816)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ca0c10b91cbb7220).

- [`document\netcdf\ncmpi_iput_vara`](../../docs/core_catalog/bindings/document.lm2#L76680)

  Begin {iput,iget,bput}_vara

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2666) · [pnetcdf.h.in:2669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2669)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3bc5df134be2ac0f).

- [`document\netcdf\ncmpi_iput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L76362)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2694)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b520fc7cec1ecf09).

- [`document\netcdf\ncmpi_iput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L74384)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2690)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5132b6c508d7674e).

- [`document\netcdf\ncmpi_iput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L75503)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_73a38b82e2d74157).

- [`document\netcdf\ncmpi_iput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L74465)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2783)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0bab6108cb44c3cf).

- [`document\netcdf\ncmpi_iput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L75587)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2698)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fa47e0762a88dee0).

- [`document\netcdf\ncmpi_iput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L78416)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2674)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b4c773066ac9b997).

- [`document\netcdf\ncmpi_iput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L78678)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2682)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f5b5950f917fb5b3).

- [`document\netcdf\ncmpi_iput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L76710)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2678)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_397b04466ed8e9b2).

- [`document\netcdf\ncmpi_iput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L73831)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2768) · [pnetcdf.h.in:2771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2771)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a7fef58c33f7351b).

- [`document\netcdf\ncmpi_iput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L74041)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2779)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_00919b6beadb550c).

- [`document\netcdf\ncmpi_iput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74312)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2787)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4024064b9c7c710f).

- [`document\netcdf\ncmpi_iput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L76837)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2775)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_533b3c55e88076bb).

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

- [`document\netcdf\nc_put_vars`](../../docs/core_catalog/bindings/document.lm2#L68327)

  Write slices of an array of values.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L923) · [netcdf.h:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L925)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cbe044c35f1a5049).

- [`document\netcdf\nc_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L67870)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_double(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1556)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5d4cd1806a999c41).

- [`document\netcdf\nc_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L69367)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_float(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1546)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1679ba527cf90511).

- [`document\netcdf\nc_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L68838)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_int(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1526)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5eed9b0e07b8eebc).

- [`document\netcdf\nc_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L68070)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_long(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1536)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_785bd341612e8110).

- [`document\netcdf\nc_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L69077)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_longlong(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1586)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4a27ddb5070b4ab1).

- [`document\netcdf\nc_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L69269)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_schar(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1506)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_55a7138402b39aed).

- [`document\netcdf\nc_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L68484)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_short(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1516)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_37079110469ab295).

- [`document\netcdf\nc_put_vars_string`](../../docs/core_catalog/bindings/document.lm2#L69006)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_string(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1606)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ab2d03b39bb6276f).

- [`document\netcdf\nc_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L68715)

  Begin {put,get}_vars

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_text(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1483) · [netcdf.h:1486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1486)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e7f60fbf9747d967).

- [`document\netcdf\nc_put_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L67465)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_ubyte(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1921)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b4e6abba1cea451b).

- [`document\netcdf\nc_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L67475)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_uchar(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1496)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ab18b33c1b4f2f53).

- [`document\netcdf\nc_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L68464)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_uint(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1576)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_18b6ad228f421465).

- [`document\netcdf\nc_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L67513)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_ulonglong(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7ade7ed717bf1a98).

- [`document\netcdf\nc_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L68538)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_ushort(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1566)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5a559ab4e30553f6).

- [`document\netcdf\ncmpi_bput_vars`](../../docs/core_catalog/bindings/document.lm2#L77790)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2920)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_81f4d009e1335d4d).

- [`document\netcdf\ncmpi_bput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L78233)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2951)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e0a6b3b81f3cf158).

- [`document\netcdf\ncmpi_bput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L78266)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2946)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_451e0d80a75544e6).

- [`document\netcdf\ncmpi_bput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L75412)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2941)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_16d128fa8fe051f0).

- [`document\netcdf\ncmpi_bput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L75168)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3029)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4cef4d903833badf).

- [`document\netcdf\ncmpi_bput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L77160)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2956)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_476677ef96c78eae).

- [`document\netcdf\ncmpi_bput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L74547)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2926)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8122db79851d2a6).

- [`document\netcdf\ncmpi_bput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L74087)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2936)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fc61fc9766523df0).

- [`document\netcdf\ncmpi_bput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L77567)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2931)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a98b1033c286c4b5).

- [`document\netcdf\ncmpi_bput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L75824)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3014)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b387de7ec3ba1427).

- [`document\netcdf\ncmpi_bput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L76030)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3024)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7f181af7901640b0).

- [`document\netcdf\ncmpi_bput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78700)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3034)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_683175096c5a5189).

- [`document\netcdf\ncmpi_bput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L74424)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3019)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_65baa80daaa3ce76).

- [`document\netcdf\ncmpi_iput_vars`](../../docs/core_catalog/bindings/document.lm2#L77804)

  Begin {iput,iget,bput}_vars

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2836) · [pnetcdf.h.in:2839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2839)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a89aa74bf22da588).

- [`document\netcdf\ncmpi_iput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L78244)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2870)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e4ad294d55bc9885).

- [`document\netcdf\ncmpi_iput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L78277)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2865)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3af78c316b400c0c).

- [`document\netcdf\ncmpi_iput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L75423)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2860)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3eb507d744c61b66).

- [`document\netcdf\ncmpi_iput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L75179)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2979)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ec8219ce40f6e1e).

- [`document\netcdf\ncmpi_iput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L77171)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2875)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3c411446a6252c2a).

- [`document\netcdf\ncmpi_iput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L74558)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2845)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c6bf903e4530f505).

- [`document\netcdf\ncmpi_iput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L74098)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2855)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6ac3e7c0dd5b8f00).

- [`document\netcdf\ncmpi_iput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L77578)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2850)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_18f6036896c9a662).

- [`document\netcdf\ncmpi_iput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L75836)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2961) · [pnetcdf.h.in:2964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2964)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a18293b6f2a0599c).

- [`document\netcdf\ncmpi_iput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L76041)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2974)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f596b76f3fcf2ca0).

- [`document\netcdf\ncmpi_iput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78711)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2984)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4973bd3e57d0d5ea).

- [`document\netcdf\ncmpi_iput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L74435)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2969)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f314eb337f4d9cde).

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

- [`document\netcdf\NC_NOTNC3_put_varm`](../../docs/core_catalog/bindings/document.lm2#L68235)

  This function only does anything for netcdf-3 files.

  **Result:** ::NC_ENOTNC3 Not a netCDF classic format file.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC3_put_varm(ncid := input_ncid; varid := input_varid; start := input_start; edges := input_edges; stride := input_stride; imapp := input_imapp; value0 := input_value0; memtype := input_memtype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dnotnc3.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc3.c#L35) · [netcdf_dispatch.h.in:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e4bdd0f8ad60c9ba).

- [`document\netcdf\nc_put_varm`](../../docs/core_catalog/bindings/document.lm2#L67536)

  Write mapped slices of an array of values.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L935) · [netcdf.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L937)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6d48329350e69b9e).

- [`document\netcdf\nc_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L67698)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_double(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1689)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1427550fef33cabf).

- [`document\netcdf\nc_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L67265)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_float(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1679)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_524bf85180a8e6d4).

- [`document\netcdf\nc_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L68108)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_int(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1659)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_60016076b4bbc8a6).

- [`document\netcdf\nc_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L68191)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_long(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1669)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ffb52f692b54d4e0).

- [`document\netcdf\nc_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L69197)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_longlong(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1719)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_58d8832afaedb96f).

- [`document\netcdf\nc_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L67957)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_schar(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1639)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_175f4b593dea77ad).

- [`document\netcdf\nc_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L69141)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_short(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1649)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_31ae203d94245f99).

- [`document\netcdf\nc_put_varm_string`](../../docs/core_catalog/bindings/document.lm2#L68560)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_string(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1739)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e6e62221957414c9).

- [`document\netcdf\nc_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L68366)

  Begin {put,get}_varm

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_text(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1616) · [netcdf.h:1619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1619)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_54c7354e2366437e).

- [`document\netcdf\nc_put_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L67979)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_ubyte(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1929)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_85a7c08085c194a3).

- [`document\netcdf\nc_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L67990)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_uchar(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1629)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f84c178b3dcc7273).

- [`document\netcdf\nc_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L69119)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_uint(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1709)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4561601d1b3a8a95).

- [`document\netcdf\nc_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L69307)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_ulonglong(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1729)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_260a51b0ca474002).

- [`document\netcdf\nc_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L67780)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_ushort(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1699)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9e1dcccbf8c75443).

- [`document\netcdf\ncmpi_bput_varm`](../../docs/core_catalog/bindings/document.lm2#L78371)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3128)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_72120e885fe2f110).

- [`document\netcdf\ncmpi_bput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L74887)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3159)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e74429780c8db077).

- [`document\netcdf\ncmpi_bput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L75647)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3154)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_88e121230bbf6071).

- [`document\netcdf\ncmpi_bput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L78301)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3149)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0e5b706cecaad9e1).

- [`document\netcdf\ncmpi_bput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L77500)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3241)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_173d0afbc482baf6).

- [`document\netcdf\ncmpi_bput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L74923)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3164)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_59bbd7fb05a342c6).

- [`document\netcdf\ncmpi_bput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L76492)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3134)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3eee8af9099d1860).

- [`document\netcdf\ncmpi_bput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L74582)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3144)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dd50f35baa9e1186).

- [`document\netcdf\ncmpi_bput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L75611)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3139)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7851fe71417a62a2).

- [`document\netcdf\ncmpi_bput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L76455)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3223)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8b42c7e6b0b1067).

- [`document\netcdf\ncmpi_bput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L76386)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3235)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_75779c0b5b87360c).

- [`document\netcdf\ncmpi_bput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L76914)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3246)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7e392ba4b673010f).

- [`document\netcdf\ncmpi_bput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L77309)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3229)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6592220b351ccedc).

- [`document\netcdf\ncmpi_iput_varm`](../../docs/core_catalog/bindings/document.lm2#L78386)

  Begin {iput,iget,bput}_varm

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3042) · [pnetcdf.h.in:3045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3045)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f14d13823e960fcb).

- [`document\netcdf\ncmpi_iput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L74899)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3077)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9062faf86811986e).

- [`document\netcdf\ncmpi_iput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L75659)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3072)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9972d62d98659cef).

- [`document\netcdf\ncmpi_iput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L78313)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3067)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c173c77e4fa37f3d).

- [`document\netcdf\ncmpi_iput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L77512)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3187)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_99df27f8d3f2b2fa).

- [`document\netcdf\ncmpi_iput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L74935)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3082)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8765d449d0a3e12f).

- [`document\netcdf\ncmpi_iput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L76504)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3051)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_399ef0ea3e97df79).

- [`document\netcdf\ncmpi_iput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L74594)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3062)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a18d414551dfa268).

- [`document\netcdf\ncmpi_iput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L75623)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3057)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c205a40b29f96c2a).

- [`document\netcdf\ncmpi_iput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L76468)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3169) · [pnetcdf.h.in:3172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3172)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_39a0f3a42032abbe).

- [`document\netcdf\ncmpi_iput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L76398)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3182)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_835ecadd2c6d0555).

- [`document\netcdf\ncmpi_iput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L76926)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_01f5f9975ae81e52).

- [`document\netcdf\ncmpi_iput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L77321)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:3177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3177)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2a8691f3d2d09c94).

### Whole variables

PnetCDF _all variants are collective; iget/iput return requests for later completion.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\nc_put_var`](../../docs/core_catalog/bindings/document.lm2#L69461)

  Write entire var of any type.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L896) · [netcdf.h:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L898)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fbb74916c051a8c7).

- [`document\netcdf\nc_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L66850)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_double(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1794)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1242e5a89d5a12ff).

- [`document\netcdf\nc_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L66864)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_float(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1788)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c0b6619bd583fc5b).

- [`document\netcdf\nc_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L66878)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_int(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1776)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2efa108038890ad2).

- [`document\netcdf\nc_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L67035)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_long(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1782)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ecc50dd14c949114).

- [`document\netcdf\nc_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L67066)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_longlong(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1812)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7006effbc3cf1be1).

- [`document\netcdf\nc_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L67094)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_schar(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1764)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_475a97cb4a6fdeaa).

- [`document\netcdf\nc_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L67080)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_short(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1770)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ac76c64d3b9296dd).

- [`document\netcdf\nc_put_var_string`](../../docs/core_catalog/bindings/document.lm2#L66836)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_string(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1824)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f740ee1176140d21).

- [`document\netcdf\nc_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L66564)

  Begin {put,get}_var

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_text(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1749) · [netcdf.h:1752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1752)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5890863367ed3b36).

- [`document\netcdf\nc_put_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L69397)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_ubyte(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1937)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c8b8bccd2667545f).

- [`document\netcdf\nc_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L69404)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_uchar(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1758)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_35f6559489961d68).

- [`document\netcdf\nc_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L69418)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_uint(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1806)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_090f058fefb61fd2).

- [`document\netcdf\nc_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L69432)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_ulonglong(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1818)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ec372efccb0ca21b).

- [`document\netcdf\nc_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L69446)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_ushort(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf.h:1800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1800)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b4c06a52b498625a).

- [`document\netcdf\ncmpi_bput_var`](../../docs/core_catalog/bindings/document.lm2#L80013)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var(ncid := input_ncid; varid := input_varid; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2588)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_119393e41b132389).

- [`document\netcdf\ncmpi_bput_var_double`](../../docs/core_catalog/bindings/document.lm2#L79505)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_double(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2607)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_91cea71f013a7f1e).

- [`document\netcdf\ncmpi_bput_var_float`](../../docs/core_catalog/bindings/document.lm2#L79550)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_float(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2604)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_03b2b3e1f3a652df).

- [`document\netcdf\ncmpi_bput_var_int`](../../docs/core_catalog/bindings/document.lm2#L79595)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_int(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2601)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_486d7629e115fda4).

- [`document\netcdf\ncmpi_bput_var_long`](../../docs/core_catalog/bindings/document.lm2#L79640)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_long(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2656)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8b494e186d074360).

- [`document\netcdf\ncmpi_bput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79685)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_longlong(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2610)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ee1d71415845e46f).

- [`document\netcdf\ncmpi_bput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79775)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_schar(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2592)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1b2d85e0ddadba8b).

- [`document\netcdf\ncmpi_bput_var_short`](../../docs/core_catalog/bindings/document.lm2#L79730)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_short(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2598)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e2c480355caab966).

- [`document\netcdf\ncmpi_bput_var_text`](../../docs/core_catalog/bindings/document.lm2#L79460)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_text(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2595)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c91eb8128f270e18).

- [`document\netcdf\ncmpi_bput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L79821)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_uchar(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2647)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8bc6dd4599f6d08f).

- [`document\netcdf\ncmpi_bput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L79867)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_uint(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2653)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_156ce377c7ef96b5).

- [`document\netcdf\ncmpi_bput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L79891)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_ulonglong(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2659)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_068e1f47e78e88d7).

- [`document\netcdf\ncmpi_bput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L79936)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_ushort(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2650)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f9b6efe21676cbb8).

- [`document\netcdf\ncmpi_iput_var`](../../docs/core_catalog/bindings/document.lm2#L80024)

  Begin {iput,iget,bput}_var

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var(ncid := input_ncid; varid := input_varid; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2535) · [pnetcdf.h.in:2538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2538)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_671ea1884b223e23).

- [`document\netcdf\ncmpi_iput_var_double`](../../docs/core_catalog/bindings/document.lm2#L79513)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_double(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2557)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f369ffe235fede07).

- [`document\netcdf\ncmpi_iput_var_float`](../../docs/core_catalog/bindings/document.lm2#L79558)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_float(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2554)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_823241a51487afa0).

- [`document\netcdf\ncmpi_iput_var_int`](../../docs/core_catalog/bindings/document.lm2#L79603)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_int(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2551)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7c4ec33667aa187c).

- [`document\netcdf\ncmpi_iput_var_long`](../../docs/core_catalog/bindings/document.lm2#L79648)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_long(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2625)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c7955a768e811bdd).

- [`document\netcdf\ncmpi_iput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79693)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_longlong(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2560)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a8a8f18297a3e663).

- [`document\netcdf\ncmpi_iput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79783)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_schar(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2542)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_062f1b9166e9cbe8).

- [`document\netcdf\ncmpi_iput_var_short`](../../docs/core_catalog/bindings/document.lm2#L79738)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_short(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2548)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_44d787fad23388c7).

- [`document\netcdf\ncmpi_iput_var_text`](../../docs/core_catalog/bindings/document.lm2#L79468)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_text(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2545)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e6c4c4bd3f75de9e).

- [`document\netcdf\ncmpi_iput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L79830)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_uchar(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2613) · [pnetcdf.h.in:2616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2616)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b7eb930cd1242750).

- [`document\netcdf\ncmpi_iput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L79875)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_uint(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2622)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_58a94560a5967373).

- [`document\netcdf\ncmpi_iput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L79899)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_ulonglong(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2628)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2cd2ded52ea533ba).

- [`document\netcdf\ncmpi_iput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L79944)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_ushort(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:2619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2619)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b0e8425cb102d0ed).

### Variable-length data, caches and format interfaces

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `typeid1` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `vlen_element`, `len`, `data`, `typeid1` | A variable-length value, its element count and data. get_vlen_element reads its contents; put_vlen_element constructs a value of the given type. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | In NC_NOTNC4_get/put_vlen_element signatures, arg1–5 corresponds to ncid, typeid1, vlen_element, len and data. Get takes len as result storage; put takes it as an element count. |

- [`document\netcdf\NC_NOTNC4_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L69789)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not a netCDF-4 file.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_put_vlen_element(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dnotnc4.c:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L404) · [netcdf_dispatch.h.in:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_75c2c788e1ed3430).

- [`document\netcdf\nc_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L69810)

  Put or get one element in a vlen array.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_EPERM Attempt to write to a read-only file.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_put_vlen_element(ncid := input_ncid; typeid1 := input_typeid1; vlen_element := input_vlen_element; len := input_len; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dvlen.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L130) · [netcdf.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L829)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d846a8435725ec33).

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
