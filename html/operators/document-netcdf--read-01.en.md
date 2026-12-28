# Reading variables — 1

Reading variables — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69551) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L78686) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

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

- [`document.netcdf\ncmpi_get_vard`](../../docs/core_catalog/bindings/document.lm2#L79054)

  Begin {put,get}_vard

  **Call shape [`ncmpi_get_vard`](../../docs/core_catalog/bindings/document.lm2#L79054):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vard(input_ncid input_varid input_filetype input_ip input_bufcount input_buftype)
  ```

  <a id="worked-capi_f2348fdc9e63b128"></a>
  **LMX example · `ncmpi_get_vard`**

  Check whether `ncmpi_get_vard` succeeded.

  ```lm2
  int:
      status := document.netcdf\pnetcdf\ncmpi_get_vard(ncid varid filetype ip bufcount buftype)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:2325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2325) · [LMX adapter: document.lm2:79036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79036) · [pnetcdf.h.in:2327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2327) · [LMX adapter: document.lm2:79036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79036)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f2348fdc9e63b128).

  <a id="reading-method-capi_f2348fdc9e63b128"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vard_all`](../../docs/core_catalog/bindings/document.lm2#L79067)

  **Call shape [`ncmpi_get_vard_all`](../../docs/core_catalog/bindings/document.lm2#L79067):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vard_all(input_ncid input_varid input_filetype input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2330) · [LMX adapter: document.lm2:79036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79036) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ae3d0e201e628dc).

  <a id="reading-method-capi_9ae3d0e201e628dc"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn`](../../docs/core_catalog/bindings/document.lm2#L80501)

  **Call shape [`ncmpi_get_varn`](../../docs/core_catalog/bindings/document.lm2#L80501):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn(input_ncid input_varid input_num input_starts input_counts input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2089) · [LMX adapter: document.lm2:80481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80481) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_afb0539728a356a8).

  <a id="reading-method-capi_afb0539728a356a8"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_all`](../../docs/core_catalog/bindings/document.lm2#L80517)

  **Call shape [`ncmpi_get_varn_all`](../../docs/core_catalog/bindings/document.lm2#L80517):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_all(input_ncid input_varid input_num input_starts input_counts input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2093) · [LMX adapter: document.lm2:80481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80481) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8cd48eea3895bfb1).

  <a id="reading-method-capi_8cd48eea3895bfb1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81382)

  **Call shape [`ncmpi_get_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81382):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_double(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2256) · [LMX adapter: document.lm2:81368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81368) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3da64b594d1f8ccf).

  <a id="reading-method-capi_3da64b594d1f8ccf"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L81394)

  **Call shape [`ncmpi_get_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L81394):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_double_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2260) · [LMX adapter: document.lm2:81368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81368) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bdeedfb42ee677ee).

  <a id="reading-method-capi_bdeedfb42ee677ee"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_float`](../../docs/core_catalog/bindings/document.lm2#L81435)

  **Call shape [`ncmpi_get_varn_float`](../../docs/core_catalog/bindings/document.lm2#L81435):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_float(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2247) · [LMX adapter: document.lm2:81421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81421) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ec9a18fecf0ff5f).

  <a id="reading-method-capi_9ec9a18fecf0ff5f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L81447)

  **Call shape [`ncmpi_get_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L81447):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_float_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2251) · [LMX adapter: document.lm2:81421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81421) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5d5858ae1d8140a4).

  <a id="reading-method-capi_5d5858ae1d8140a4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81488)

  **Call shape [`ncmpi_get_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81488):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_int(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2238) · [LMX adapter: document.lm2:81474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81474) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4eea748245024060).

  <a id="reading-method-capi_4eea748245024060"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L81500)

  **Call shape [`ncmpi_get_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L81500):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_int_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2242) · [LMX adapter: document.lm2:81474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81474) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_891cfcda9eafdbd9).

  <a id="reading-method-capi_891cfcda9eafdbd9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81540)

  **Call shape [`ncmpi_get_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81540):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_long(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2304) · [LMX adapter: document.lm2:81526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81526) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_26c366c73860dc62).

  <a id="reading-method-capi_26c366c73860dc62"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L81552)

  **Call shape [`ncmpi_get_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L81552):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_long_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2308) · [LMX adapter: document.lm2:81526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81526) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3ae590a16f905af6).

  <a id="reading-method-capi_3ae590a16f905af6"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81593)

  **Call shape [`ncmpi_get_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81593):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2265) · [LMX adapter: document.lm2:81579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81579) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a7056f378fad99a5).

  <a id="reading-method-capi_a7056f378fad99a5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L81605)

  **Call shape [`ncmpi_get_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L81605):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_longlong_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2269) · [LMX adapter: document.lm2:81579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81579) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_480ff2d3e62d22f8).

  <a id="reading-method-capi_480ff2d3e62d22f8"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81646)

  **Call shape [`ncmpi_get_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81646):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_schar(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2220) · [LMX adapter: document.lm2:81632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81632) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e5fda81dd7014681).

  <a id="reading-method-capi_e5fda81dd7014681"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L81658)

  **Call shape [`ncmpi_get_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L81658):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_schar_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2224) · [LMX adapter: document.lm2:81632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81632) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ab63f9c0cf12ff9).

  <a id="reading-method-capi_9ab63f9c0cf12ff9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81699)

  **Call shape [`ncmpi_get_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81699):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_short(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2229) · [LMX adapter: document.lm2:81685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81685) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5877813906f62dc7).

  <a id="reading-method-capi_5877813906f62dc7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L81711)

  **Call shape [`ncmpi_get_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L81711):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_short_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2233) · [LMX adapter: document.lm2:81685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81685) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8dd73d92cefd4c2).

  <a id="reading-method-capi_b8dd73d92cefd4c2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81328)

  End Skip Prototypes for Fortran binding

  **Call shape [`ncmpi_get_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81328):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_text(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2208) · [LMX adapter: document.lm2:81313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81313) · [pnetcdf.h.in:2211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2211) · [LMX adapter: document.lm2:81313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81313)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f3b2be7e0ceb2571).

  <a id="reading-method-capi_f3b2be7e0ceb2571"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L81340)

  **Call shape [`ncmpi_get_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L81340):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_text_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2215) · [LMX adapter: document.lm2:81313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81313) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_25f1778ec57451df).

  <a id="reading-method-capi_25f1778ec57451df"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81753)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_get_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81753):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2274) · [LMX adapter: document.lm2:81738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81738) · [pnetcdf.h.in:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2277) · [LMX adapter: document.lm2:81738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81738)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_df2864906fe64074).

  <a id="reading-method-capi_df2864906fe64074"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L81765)

  **Call shape [`ncmpi_get_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L81765):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_uchar_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2281) · [LMX adapter: document.lm2:81738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81738) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0c8895c4320e54c5).

  <a id="reading-method-capi_0c8895c4320e54c5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81807)

  **Call shape [`ncmpi_get_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81807):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_uint(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2295) · [LMX adapter: document.lm2:81793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81793) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c1d0fb6408822c4c).

  <a id="reading-method-capi_c1d0fb6408822c4c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L81819)

  **Call shape [`ncmpi_get_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L81819):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_uint_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2299) · [LMX adapter: document.lm2:81793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81793) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a01fadda13600ec4).

  <a id="reading-method-capi_a01fadda13600ec4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81860)

  **Call shape [`ncmpi_get_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81860):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_ulonglong(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2313) · [LMX adapter: document.lm2:81846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81846) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_16124ebab61a9e12).

  <a id="reading-method-capi_16124ebab61a9e12"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L81872)

  **Call shape [`ncmpi_get_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L81872):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_ulonglong_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2317) · [LMX adapter: document.lm2:81846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81846) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c6fbaa379e4b782f).

  <a id="reading-method-capi_c6fbaa379e4b782f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L81891)

  **Call shape [`ncmpi_get_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L81891):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_ushort(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2286) · [LMX adapter: document.lm2:81877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81877) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7fdf24fae86416fb).

  <a id="reading-method-capi_7fdf24fae86416fb"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L81903)

  **Call shape [`ncmpi_get_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L81903):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varn_ushort_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2290) · [LMX adapter: document.lm2:81877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81877) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1ecb3073310e64fe).

  <a id="reading-method-capi_1ecb3073310e64fe"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varn`](../../docs/core_catalog/bindings/document.lm2#L80785)

  **Call shape [`ncmpi_iget_varn`](../../docs/core_catalog/bindings/document.lm2#L80785):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varn(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3263) · [LMX adapter: document.lm2:80762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80762) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_010329751e030bbb).

  <a id="reading-method-capi_010329751e030bbb"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81416)

  **Call shape [`ncmpi_iget_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81416):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varn_double(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3359) · [LMX adapter: document.lm2:81399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81399) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_55695e2488f4e303).

  <a id="reading-method-capi_55695e2488f4e303"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varn_float`](../../docs/core_catalog/bindings/document.lm2#L81469)

  **Call shape [`ncmpi_iget_varn_float`](../../docs/core_catalog/bindings/document.lm2#L81469):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varn_float(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3354) · [LMX adapter: document.lm2:81452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81452) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4a58d6ebe4da9b90).

  <a id="reading-method-capi_4a58d6ebe4da9b90"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81521)

  **Call shape [`ncmpi_iget_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81521):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varn_int(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3349) · [LMX adapter: document.lm2:81505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81505) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c5ed44aac06617d2).

  <a id="reading-method-capi_c5ed44aac06617d2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81574)

  **Call shape [`ncmpi_iget_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81574):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varn_long(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3388) · [LMX adapter: document.lm2:81557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81557) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_165fdbda84fe6654).

  <a id="reading-method-capi_165fdbda84fe6654"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81627)

  **Call shape [`ncmpi_iget_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81627):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3364) · [LMX adapter: document.lm2:81610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81610) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a78d687d4ae3b8b2).

  <a id="reading-method-capi_a78d687d4ae3b8b2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81680)

  **Call shape [`ncmpi_iget_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81680):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varn_schar(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3339) · [LMX adapter: document.lm2:81663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81663) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ec3c7ce39b1c5ef1).

  <a id="reading-method-capi_ec3c7ce39b1c5ef1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81733)

  **Call shape [`ncmpi_iget_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81733):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varn_short(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3344) · [LMX adapter: document.lm2:81716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81716) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f58970224bbba885).

  <a id="reading-method-capi_f58970224bbba885"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81363)

  End Skip Prototypes for Fortran binding

  **Call shape [`ncmpi_iget_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81363):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varn_text(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3331) · [LMX adapter: document.lm2:81345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81345) · [pnetcdf.h.in:3334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3334) · [LMX adapter: document.lm2:81345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81345)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_db8a0c73a9703a9e).

  <a id="reading-method-capi_db8a0c73a9703a9e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81788)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iget_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81788):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3370) · [LMX adapter: document.lm2:81770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81770) · [pnetcdf.h.in:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3373) · [LMX adapter: document.lm2:81770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81770)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_faf99d4fc477041a).

  <a id="reading-method-capi_faf99d4fc477041a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### One element

The index contains one coordinate for each variable dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `ip` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `start`, `indexp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document.netcdf\nc_get_var1`](../../docs/core_catalog/bindings/document.lm2#L74353)

  Read one value.

  **Call shape [`nc_get_var1`](../../docs/core_catalog/bindings/document.lm2#L74353):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1(input_ncid input_varid input_indexp input_ip)
  ```

  <a id="worked-capi_a471243a43cccbbb"></a>
  **LMX example · `nc_get_var1`**

  Check whether `nc_get_var1` succeeded.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_get_var1(ncid varid indexp ip)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarget.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-894)

  Source: [netcdf.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-909) · [LMX adapter: document.lm2:74340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74340) · [netcdf.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-911) · [LMX adapter: document.lm2:74340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74340)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a471243a43cccbbb).

  <a id="reading-method-capi_a471243a43cccbbb"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L74387)

  **Call shape [`nc_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L74387):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_double(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-944)

  Source: [netcdf.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1333) · [LMX adapter: document.lm2:74375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74375) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_65b2ee01a98d8ba4).

  <a id="reading-method-capi_65b2ee01a98d8ba4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L74404)

  **Call shape [`nc_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L74404):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_float(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-937)

  Source: [netcdf.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1327) · [LMX adapter: document.lm2:74392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74392) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_154cbf128e3297a4).

  <a id="reading-method-capi_154cbf128e3297a4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L74421)

  **Call shape [`nc_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L74421):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_int(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-924)

  Source: [netcdf.h:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1315) · [LMX adapter: document.lm2:74409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74409) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_af34312d994bb2e9).

  <a id="reading-method-capi_af34312d994bb2e9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L74438)

  **Call shape [`nc_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L74438):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_long(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-930)

  Source: [netcdf.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1321) · [LMX adapter: document.lm2:74426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74426) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_50a04881e8545ff4).

  <a id="reading-method-capi_50a04881e8545ff4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L74455)

  **Call shape [`nc_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L74455):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_longlong(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-972)

  Source: [netcdf.h:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1356) · [LMX adapter: document.lm2:74443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74443) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ccade67a83b0b08e).

  <a id="reading-method-capi_ccade67a83b0b08e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L74489)

  **Call shape [`nc_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L74489):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_schar(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-906)

  Source: [netcdf.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1300) · [LMX adapter: document.lm2:74477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74477) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_820e0204f8611fad).

  <a id="reading-method-capi_820e0204f8611fad"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L74506)

  **Call shape [`nc_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L74506):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_short(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-918)

  Source: [netcdf.h:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1308) · [LMX adapter: document.lm2:74494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74494) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c5c05cab3bff13a3).

  <a id="reading-method-capi_c5c05cab3bff13a3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_string`](../../docs/core_catalog/bindings/document.lm2#L74472)

  **Call shape [`nc_get_var1_string`](../../docs/core_catalog/bindings/document.lm2#L74472):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_string(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-986)

  Source: [netcdf.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1372) · [LMX adapter: document.lm2:74460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74460) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b76023b5b5fe675d).

  <a id="reading-method-capi_b76023b5b5fe675d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L74370)

  **Call shape [`nc_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L74370):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_text(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-900)

  Source: [netcdf.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1285) · [LMX adapter: document.lm2:74358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74358) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f12d93e4c42a82ba).

  <a id="reading-method-capi_f12d93e4c42a82ba"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74523)

  **Call shape [`nc_get_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74523):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_ubyte(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-951)

  Source: [netcdf.h:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1912) · [LMX adapter: document.lm2:74511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74511) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7d2b02b2a4361f1b).

  <a id="reading-method-capi_7d2b02b2a4361f1b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L74533)

  **Call shape [`nc_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L74533):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_uchar(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-912)

  Source: [netcdf.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1292) · [LMX adapter: document.lm2:74511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74511) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_dc8751494f569cee).

  <a id="reading-method-capi_dc8751494f569cee"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L74550)

  **Call shape [`nc_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L74550):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_uint(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-965)

  Source: [netcdf.h:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1348) · [LMX adapter: document.lm2:74538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74538) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e681ca87d6ae1718).

  <a id="reading-method-capi_e681ca87d6ae1718"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74567)

  **Call shape [`nc_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74567):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_ulonglong(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-979)

  Source: [netcdf.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1364) · [LMX adapter: document.lm2:74555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74555) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ea9a22701d4ad59a).

  <a id="reading-method-capi_ea9a22701d4ad59a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L74584)

  **Call shape [`nc_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L74584):**

  ```lm2
  document.netcdf\netcdf\nc_get_var1_ushort(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-958)

  Source: [netcdf.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1340) · [LMX adapter: document.lm2:74572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74572) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_28509043defc9c5d).

  <a id="reading-method-capi_28509043defc9c5d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1`](../../docs/core_catalog/bindings/document.lm2#L82898)

  **Call shape [`ncmpi_get_var1`](../../docs/core_catalog/bindings/document.lm2#L82898):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1(input_ncid input_varid input_start input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1127) · [LMX adapter: document.lm2:82881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82881) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9aa616035240f632).

  <a id="reading-method-capi_9aa616035240f632"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_all`](../../docs/core_catalog/bindings/document.lm2#L82911)

  **Call shape [`ncmpi_get_var1_all`](../../docs/core_catalog/bindings/document.lm2#L82911):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_all(input_ncid input_varid input_start input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1130) · [LMX adapter: document.lm2:82881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82881) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fdca5d4a07d12fc9).

  <a id="reading-method-capi_fdca5d4a07d12fc9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L88066)

  **Call shape [`ncmpi_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L88066):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_double(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1169) · [LMX adapter: document.lm2:88055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88055) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_922cc24a1a079d36).

  <a id="reading-method-capi_922cc24a1a079d36"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L88075)

  **Call shape [`ncmpi_get_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L88075):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_double_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1172) · [LMX adapter: document.lm2:88055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88055) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_872ef64ca00bc9d7).

  <a id="reading-method-capi_872ef64ca00bc9d7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L88110)

  **Call shape [`ncmpi_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L88110):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_float(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1162) · [LMX adapter: document.lm2:88099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88099) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_394dae5b4f3aec41).

  <a id="reading-method-capi_394dae5b4f3aec41"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L88119)

  **Call shape [`ncmpi_get_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L88119):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_float_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1165) · [LMX adapter: document.lm2:88099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88099) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bd1e28ed75830c5f).

  <a id="reading-method-capi_bd1e28ed75830c5f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L88154)

  **Call shape [`ncmpi_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L88154):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_int(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1155) · [LMX adapter: document.lm2:88143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88143) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_57858b6eae7dabff).

  <a id="reading-method-capi_57858b6eae7dabff"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L88163)

  **Call shape [`ncmpi_get_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L88163):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_int_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1158) · [LMX adapter: document.lm2:88143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88143) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_aee8ef1bb42eac2c).

  <a id="reading-method-capi_aee8ef1bb42eac2c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L88197)

  **Call shape [`ncmpi_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L88197):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_long(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1242) · [LMX adapter: document.lm2:88186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88186) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e35fabbfddf9805c).

  <a id="reading-method-capi_e35fabbfddf9805c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L88206)

  **Call shape [`ncmpi_get_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L88206):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_long_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1245) · [LMX adapter: document.lm2:88186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88186) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a71d7042bd390612).

  <a id="reading-method-capi_a71d7042bd390612"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L88241)

  **Call shape [`ncmpi_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L88241):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_longlong(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1176) · [LMX adapter: document.lm2:88230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88230) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_204b0dc681ac0c89).

  <a id="reading-method-capi_204b0dc681ac0c89"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88250)

  **Call shape [`ncmpi_get_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88250):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_longlong_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1179) · [LMX adapter: document.lm2:88230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88230) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_015f0f3ea91df7b3).

  <a id="reading-method-capi_015f0f3ea91df7b3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L88285)

  **Call shape [`ncmpi_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L88285):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_schar(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1141) · [LMX adapter: document.lm2:88274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88274) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_548c3a392f19191e).

  <a id="reading-method-capi_548c3a392f19191e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88294)

  **Call shape [`ncmpi_get_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88294):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_schar_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1144) · [LMX adapter: document.lm2:88274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88274) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_04e5297e6af893f4).

  <a id="reading-method-capi_04e5297e6af893f4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L88329)

  **Call shape [`ncmpi_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L88329):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_short(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1148) · [LMX adapter: document.lm2:88318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88318) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_402eb989caaa8292).

  <a id="reading-method-capi_402eb989caaa8292"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L88338)

  **Call shape [`ncmpi_get_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L88338):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_short_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1151) · [LMX adapter: document.lm2:88318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88318) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9a268fb3bd55c2cd).

  <a id="reading-method-capi_9a268fb3bd55c2cd"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82952)

  **Call shape [`ncmpi_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82952):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_text(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1134) · [LMX adapter: document.lm2:82941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82941) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_696659d870d52165).

  <a id="reading-method-capi_696659d870d52165"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L82961)

  **Call shape [`ncmpi_get_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L82961):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_text_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1137) · [LMX adapter: document.lm2:82941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82941) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_97e1a1f8759a66b1).

  <a id="reading-method-capi_97e1a1f8759a66b1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L88373)

  **Call shape [`ncmpi_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L88373):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_uchar(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1221) · [LMX adapter: document.lm2:88362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88362) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2cf36ae57108f1a4).

  <a id="reading-method-capi_2cf36ae57108f1a4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88382)

  **Call shape [`ncmpi_get_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88382):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_uchar_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1224) · [LMX adapter: document.lm2:88362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88362) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8c1b92faa39273a).

  <a id="reading-method-capi_b8c1b92faa39273a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L88417)

  **Call shape [`ncmpi_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L88417):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_uint(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1235) · [LMX adapter: document.lm2:88406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88406) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56bdc3059f574e91).

  <a id="reading-method-capi_56bdc3059f574e91"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88426)

  **Call shape [`ncmpi_get_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88426):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_uint_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1238) · [LMX adapter: document.lm2:88406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88406) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_30135a6b5bdb6411).

  <a id="reading-method-capi_30135a6b5bdb6411"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88461)

  **Call shape [`ncmpi_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88461):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_ulonglong(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1249) · [LMX adapter: document.lm2:88450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88450) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_80fbd92e8f214fbc).

  <a id="reading-method-capi_80fbd92e8f214fbc"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88470)

  **Call shape [`ncmpi_get_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88470):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_ulonglong_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1252) · [LMX adapter: document.lm2:88450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88450) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_901ed9fbebcee6cd).

  <a id="reading-method-capi_901ed9fbebcee6cd"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L88505)

  **Call shape [`ncmpi_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L88505):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_ushort(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1228) · [LMX adapter: document.lm2:88494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88494) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_28c7ffa26e81ef66).

  <a id="reading-method-capi_28c7ffa26e81ef66"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88514)

  **Call shape [`ncmpi_get_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88514):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var1_ushort_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1231) · [LMX adapter: document.lm2:88494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88494) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e34b9f6198754189).

  <a id="reading-method-capi_e34b9f6198754189"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var1`](../../docs/core_catalog/bindings/document.lm2#L82936)

  **Call shape [`ncmpi_iget_var1`](../../docs/core_catalog/bindings/document.lm2#L82936):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var1(input_ncid input_varid input_start input_ip input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2405) · [LMX adapter: document.lm2:82916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82916) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_88c5d52ea5bfa67a).

  <a id="reading-method-capi_88c5d52ea5bfa67a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L88094)

  **Call shape [`ncmpi_iget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L88094):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var1_double(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2429) · [LMX adapter: document.lm2:88080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88080) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e2a580899dc09142).

  <a id="reading-method-capi_e2a580899dc09142"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L88138)

  **Call shape [`ncmpi_iget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L88138):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var1_float(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2425) · [LMX adapter: document.lm2:88124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88124) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_814ea5586f996585).

  <a id="reading-method-capi_814ea5586f996585"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L88181)

  **Call shape [`ncmpi_iget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L88181):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var1_int(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2421) · [LMX adapter: document.lm2:88168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88168) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09342f776c2d5077).

  <a id="reading-method-capi_09342f776c2d5077"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L88225)

  **Call shape [`ncmpi_iget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L88225):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var1_long(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2504) · [LMX adapter: document.lm2:88211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88211) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ef780992bb843873).

  <a id="reading-method-capi_ef780992bb843873"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L88269)

  **Call shape [`ncmpi_iget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L88269):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var1_longlong(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2433) · [LMX adapter: document.lm2:88255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88255) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f0e891a59b9aceb7).

  <a id="reading-method-capi_f0e891a59b9aceb7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L88313)

  **Call shape [`ncmpi_iget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L88313):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var1_schar(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2409) · [LMX adapter: document.lm2:88299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88299) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5428c63aeefaef28).

  <a id="reading-method-capi_5428c63aeefaef28"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L88357)

  **Call shape [`ncmpi_iget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L88357):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var1_short(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2417) · [LMX adapter: document.lm2:88343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88343) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_02b1fc7896af1f7b).

  <a id="reading-method-capi_02b1fc7896af1f7b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82980)

  **Call shape [`ncmpi_iget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82980):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var1_text(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2413) · [LMX adapter: document.lm2:82966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82966) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_736102db7f65278b).

  <a id="reading-method-capi_736102db7f65278b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L88401)

  **Call shape [`ncmpi_iget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L88401):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var1_uchar(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2492) · [LMX adapter: document.lm2:88387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88387) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_36631699e94d596f).

  <a id="reading-method-capi_36631699e94d596f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L88445)

  **Call shape [`ncmpi_iget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L88445):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var1_uint(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2500) · [LMX adapter: document.lm2:88431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88431) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1336da3fbbe03540).

  <a id="reading-method-capi_1336da3fbbe03540"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88489)

  **Call shape [`ncmpi_iget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88489):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var1_ulonglong(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2508) · [LMX adapter: document.lm2:88475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88475) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4ca09308a6a05bc7).

  <a id="reading-method-capi_4ca09308a6a05bc7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L88533)

  **Call shape [`ncmpi_iget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L88533):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var1_ushort(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2496) · [LMX adapter: document.lm2:88519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88519) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5b3db5c36a6b8c7b).

  <a id="reading-method-capi_5b3db5c36a6b8c7b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Rectangular blocks

start specifies the origin; count gives the number of elements along each axis.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `ip` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `start`, `count`, `startp`, `countp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document.netcdf\nc_get_vara`](../../docs/core_catalog/bindings/document.lm2#L73981)

  Read an array of values.

  **Call shape [`nc_get_vara`](../../docs/core_catalog/bindings/document.lm2#L73981):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara(input_ncid input_varid input_startp input_countp input_ip)
  ```

  <a id="worked-capi_3331d2877bd62314"></a>
  **LMX example · `nc_get_vara`**

  Check whether `nc_get_vara` succeeded.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_get_vara(ncid varid startp countp ip)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarget.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-746)

  Source: [netcdf.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-918) · [LMX adapter: document.lm2:73966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73966) · [netcdf.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-920) · [LMX adapter: document.lm2:73966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73966)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3331d2877bd62314).

  <a id="reading-method-capi_3331d2877bd62314"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L74019)

  **Call shape [`nc_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L74019):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_double(input_ncid input_varid input_startp input_countp input_ip)
  ```

  <a id="worked-capi_9303683bf308d7f0"></a>
  **LMX example · `nc_get_vara_double`**

  The variable has dimensions [time,row,column]. start contains [2,0,0], count contains [1,2,3], and output holds six double values.

  ```lm2
  file_id :int
  document.netcdf\netcdf\nc_open("readings.nc" scientific_formats_netcdf.NC_NOWRITE() @file_id)
  name :[]char "temperature\0"
  variable_id :int
  document.netcdf\netcdf\nc_inq_varid(file_id @name[0] @variable_id)
  start :[3]size_t [2 0 0]
  count :[3]size_t [1 2 3]
  output :[6]double
  document.netcdf\netcdf\nc_get_vara_double(file_id variable_id @start[0] @count[0] @output[0])
  ```

  This reads only time index 2 and a rectangle of two rows and three columns. Shape selection neither converts units nor interprets fill values.

  **C implementation:** [dvarget.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-808)

  Source: [netcdf.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1439) · [LMX adapter: document.lm2:74005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74005) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9303683bf308d7f0).

  <a id="reading-method-capi_9303683bf308d7f0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L74038)

  **Call shape [`nc_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L74038):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_float(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-801)

  Source: [netcdf.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1431) · [LMX adapter: document.lm2:74024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74024) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_153347aea144ab65).

  <a id="reading-method-capi_153347aea144ab65"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L74057)

  **Call shape [`nc_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L74057):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_int(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-787)

  Source: [netcdf.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1415) · [LMX adapter: document.lm2:74043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74043) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d15d238a9de600d7).

  <a id="reading-method-capi_d15d238a9de600d7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L74076)

  **Call shape [`nc_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L74076):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_long(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-794)

  Source: [netcdf.h:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1423) · [LMX adapter: document.lm2:74062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74062) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_29311d6659fbf454).

  <a id="reading-method-capi_29311d6659fbf454"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L74095)

  **Call shape [`nc_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L74095):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_longlong(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-836)

  Source: [netcdf.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1463) · [LMX adapter: document.lm2:74081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74081) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e6edffdf4b92f6bb).

  <a id="reading-method-capi_e6edffdf4b92f6bb"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L74133)

  **Call shape [`nc_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L74133):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_schar(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-766)

  Source: [netcdf.h:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1399) · [LMX adapter: document.lm2:74119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74119) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_78a6d425402ab53d).

  <a id="reading-method-capi_78a6d425402ab53d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L74152)

  **Call shape [`nc_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L74152):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_short(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-780)

  Source: [netcdf.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1407) · [LMX adapter: document.lm2:74138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74138) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fb7d368498ebff92).

  <a id="reading-method-capi_fb7d368498ebff92"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_string`](../../docs/core_catalog/bindings/document.lm2#L74114)

  **Call shape [`nc_get_vara_string`](../../docs/core_catalog/bindings/document.lm2#L74114):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_string(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-850)

  Source: [netcdf.h:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1479) · [LMX adapter: document.lm2:74100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74100) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_490f42b1f5b34333).

  <a id="reading-method-capi_490f42b1f5b34333"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L74000)

  **Call shape [`nc_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L74000):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_text(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-759)

  Source: [netcdf.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1383) · [LMX adapter: document.lm2:73986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73986) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_14f1c0d75910d5ad).

  <a id="reading-method-capi_14f1c0d75910d5ad"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74171)

  **Call shape [`nc_get_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74171):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_ubyte(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-815)

  Source: [netcdf.h:1918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1918) · [LMX adapter: document.lm2:74157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74157) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_97337955dddadd26).

  <a id="reading-method-capi_97337955dddadd26"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L74183)

  **Call shape [`nc_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L74183):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_uchar(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-773)

  Source: [netcdf.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1391) · [LMX adapter: document.lm2:74157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74157) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d00c2940483953d1).

  <a id="reading-method-capi_d00c2940483953d1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L74202)

  **Call shape [`nc_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L74202):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_uint(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-829)

  Source: [netcdf.h:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1455) · [LMX adapter: document.lm2:74188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74188) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4c0b4d8ac3b6f187).

  <a id="reading-method-capi_4c0b4d8ac3b6f187"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74221)

  **Call shape [`nc_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74221):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_ulonglong(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-843)

  Source: [netcdf.h:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1471) · [LMX adapter: document.lm2:74207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74207) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_006e227b973fbd89).

  <a id="reading-method-capi_006e227b973fbd89"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L74240)

  **Call shape [`nc_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L74240):**

  ```lm2
  document.netcdf\netcdf\nc_get_vara_ushort(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-822)

  Source: [netcdf.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1447) · [LMX adapter: document.lm2:74226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74226) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_95dea61f39bff82a).

  <a id="reading-method-capi_95dea61f39bff82a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara`](../../docs/core_catalog/bindings/document.lm2#L83874)

  **Call shape [`ncmpi_get_vara`](../../docs/core_catalog/bindings/document.lm2#L83874):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara(input_ncid input_varid input_start input_count input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1463) · [LMX adapter: document.lm2:83855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83855) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e1e720860c97c2b4).

  <a id="reading-method-capi_e1e720860c97c2b4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_all`](../../docs/core_catalog/bindings/document.lm2#L83889)

  **Call shape [`ncmpi_get_vara_all`](../../docs/core_catalog/bindings/document.lm2#L83889):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_all(input_ncid input_varid input_start input_count input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1467) · [LMX adapter: document.lm2:83855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83855) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5d856e8cc1b34d59).

  <a id="reading-method-capi_5d856e8cc1b34d59"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L87519)

  **Call shape [`ncmpi_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L87519):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_double(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1507) · [LMX adapter: document.lm2:87506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87506) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f648541785a160e7).

  <a id="reading-method-capi_f648541785a160e7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L87530)

  **Call shape [`ncmpi_get_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L87530):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_double_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1510) · [LMX adapter: document.lm2:87506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87506) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_53d67dac3251ce42).

  <a id="reading-method-capi_53d67dac3251ce42"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L87569)

  **Call shape [`ncmpi_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L87569):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_float(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1500) · [LMX adapter: document.lm2:87556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87556) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8a4065236f57da7).

  <a id="reading-method-capi_b8a4065236f57da7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L87580)

  **Call shape [`ncmpi_get_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L87580):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_float_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1503) · [LMX adapter: document.lm2:87556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87556) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_905a84804c3cb3c8).

  <a id="reading-method-capi_905a84804c3cb3c8"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L87619)

  **Call shape [`ncmpi_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L87619):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_int(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1493) · [LMX adapter: document.lm2:87606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87606) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_97509db9e5d4943e).

  <a id="reading-method-capi_97509db9e5d4943e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L87630)

  **Call shape [`ncmpi_get_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L87630):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_int_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1496) · [LMX adapter: document.lm2:87606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87606) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea74f9950be02d27).

  <a id="reading-method-capi_ea74f9950be02d27"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L87668)

  **Call shape [`ncmpi_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L87668):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_long(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1580) · [LMX adapter: document.lm2:87655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87655) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c8bcd0b8084d99f2).

  <a id="reading-method-capi_c8bcd0b8084d99f2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L87679)

  **Call shape [`ncmpi_get_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L87679):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_long_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1583) · [LMX adapter: document.lm2:87655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87655) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a58e697892e6b582).

  <a id="reading-method-capi_a58e697892e6b582"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L87718)

  **Call shape [`ncmpi_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L87718):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_longlong(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1514) · [LMX adapter: document.lm2:87705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87705) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8aec1f2b2e7d2eb).

  <a id="reading-method-capi_f8aec1f2b2e7d2eb"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L87729)

  **Call shape [`ncmpi_get_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L87729):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_longlong_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1517) · [LMX adapter: document.lm2:87705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87705) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bc595dc6a7f840d0).

  <a id="reading-method-capi_bc595dc6a7f840d0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L87768)

  **Call shape [`ncmpi_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L87768):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_schar(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1479) · [LMX adapter: document.lm2:87755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87755) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d968d3be9309c0f6).

  <a id="reading-method-capi_d968d3be9309c0f6"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L87779)

  **Call shape [`ncmpi_get_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L87779):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_schar_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1482) · [LMX adapter: document.lm2:87755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87755) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_13636eeadf93770f).

  <a id="reading-method-capi_13636eeadf93770f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L87818)

  **Call shape [`ncmpi_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L87818):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_short(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1486) · [LMX adapter: document.lm2:87805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87805) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4ece339801443803).

  <a id="reading-method-capi_4ece339801443803"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L87829)

  **Call shape [`ncmpi_get_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L87829):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_short_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1489) · [LMX adapter: document.lm2:87805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87805) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b6925bb7ce7b12eb).

  <a id="reading-method-capi_b6925bb7ce7b12eb"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83907)

  **Call shape [`ncmpi_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83907):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_text(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1472) · [LMX adapter: document.lm2:83894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83894) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_514974af164bef7e).

  <a id="reading-method-capi_514974af164bef7e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L83918)

  **Call shape [`ncmpi_get_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L83918):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_text_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1475) · [LMX adapter: document.lm2:83894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83894) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6a0a6bee52b4b75e).

  <a id="reading-method-capi_6a0a6bee52b4b75e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L87868)

  **Call shape [`ncmpi_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L87868):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_uchar(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1559) · [LMX adapter: document.lm2:87855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87855) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ddfe15675b350f9).

  <a id="reading-method-capi_9ddfe15675b350f9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L87879)

  **Call shape [`ncmpi_get_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L87879):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_uchar_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1562) · [LMX adapter: document.lm2:87855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87855) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_eacf54748b257d77).

  <a id="reading-method-capi_eacf54748b257d77"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L87918)

  **Call shape [`ncmpi_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L87918):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_uint(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1573) · [LMX adapter: document.lm2:87905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87905) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d8bfbc095dddf4ff).

  <a id="reading-method-capi_d8bfbc095dddf4ff"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L87929)

  **Call shape [`ncmpi_get_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L87929):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_uint_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1576) · [LMX adapter: document.lm2:87905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87905) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_84727e78fe6667ca).

  <a id="reading-method-capi_84727e78fe6667ca"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87968)

  **Call shape [`ncmpi_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87968):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_ulonglong(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1587) · [LMX adapter: document.lm2:87955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87955) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e8decd7c218fbd87).

  <a id="reading-method-capi_e8decd7c218fbd87"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L87979)

  **Call shape [`ncmpi_get_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L87979):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_ulonglong_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1590) · [LMX adapter: document.lm2:87955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87955) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_93f23c8a7ba9a489).

  <a id="reading-method-capi_93f23c8a7ba9a489"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L88018)

  **Call shape [`ncmpi_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L88018):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_ushort(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1566) · [LMX adapter: document.lm2:88005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88005) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d143d6ba33274d60).

  <a id="reading-method-capi_d143d6ba33274d60"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88029)

  **Call shape [`ncmpi_get_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88029):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vara_ushort_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1569) · [LMX adapter: document.lm2:88005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88005) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4eabf02c9483132b).

  <a id="reading-method-capi_4eabf02c9483132b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_vara`](../../docs/core_catalog/bindings/document.lm2#L83850)

  **Call shape [`ncmpi_iget_vara`](../../docs/core_catalog/bindings/document.lm2#L83850):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vara(input_ncid input_varid input_start input_count input_ip input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2702) · [LMX adapter: document.lm2:83828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83828) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_839a6c7365955220).

  <a id="reading-method-capi_839a6c7365955220"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L87551)

  **Call shape [`ncmpi_iget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L87551):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vara_double(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2727) · [LMX adapter: document.lm2:87535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87535) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9a4f78784c84e072).

  <a id="reading-method-capi_9a4f78784c84e072"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L87601)

  **Call shape [`ncmpi_iget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L87601):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vara_float(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2723) · [LMX adapter: document.lm2:87585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87585) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9113d97fe95a49df).

  <a id="reading-method-capi_9113d97fe95a49df"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L87650)

  **Call shape [`ncmpi_iget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L87650):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vara_int(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2719) · [LMX adapter: document.lm2:87635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87635) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_38d295e069eaa462).

  <a id="reading-method-capi_38d295e069eaa462"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L87700)

  **Call shape [`ncmpi_iget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L87700):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vara_long(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2804) · [LMX adapter: document.lm2:87684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87684) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_952eb52e838b3243).

  <a id="reading-method-capi_952eb52e838b3243"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L87750)

  **Call shape [`ncmpi_iget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L87750):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vara_longlong(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2731) · [LMX adapter: document.lm2:87734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87734) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_107517a768862e07).

  <a id="reading-method-capi_107517a768862e07"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L87800)

  **Call shape [`ncmpi_iget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L87800):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vara_schar(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2707) · [LMX adapter: document.lm2:87784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87784) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_32597bd295fafdcd).

  <a id="reading-method-capi_32597bd295fafdcd"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L87850)

  **Call shape [`ncmpi_iget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L87850):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vara_short(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2715) · [LMX adapter: document.lm2:87834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87834) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a1e33e6fa311689d).

  <a id="reading-method-capi_a1e33e6fa311689d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83939)

  **Call shape [`ncmpi_iget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83939):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vara_text(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2711) · [LMX adapter: document.lm2:83923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83923) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d65cf93e2e3054a3).

  <a id="reading-method-capi_d65cf93e2e3054a3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L87900)

  **Call shape [`ncmpi_iget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L87900):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vara_uchar(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2792) · [LMX adapter: document.lm2:87884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87884) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea84a904bf7203b4).

  <a id="reading-method-capi_ea84a904bf7203b4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L87950)

  **Call shape [`ncmpi_iget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L87950):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vara_uint(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2800) · [LMX adapter: document.lm2:87934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87934) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8624778209ec5750).

  <a id="reading-method-capi_8624778209ec5750"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88000)

  **Call shape [`ncmpi_iget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88000):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vara_ulonglong(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2808) · [LMX adapter: document.lm2:87984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87984) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_85fe0aa8a92bd10b).

  <a id="reading-method-capi_85fe0aa8a92bd10b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L88050)

  **Call shape [`ncmpi_iget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L88050):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vara_ushort(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2796) · [LMX adapter: document.lm2:88034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88034) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6fa828e8a02cafa6).

  <a id="reading-method-capi_6fa828e8a02cafa6"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Strided blocks

stride selects the distance between adjacent elements along each file dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `ip` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `start`, `count`, `startp`, `countp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stride`, `stridep` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document.netcdf\nc_get_vars`](../../docs/core_catalog/bindings/document.lm2#L73497)

  Read slices of an array of values.

  **Call shape [`nc_get_vars`](../../docs/core_catalog/bindings/document.lm2#L73497):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  <a id="worked-capi_e8141bdc3075ef89"></a>
  **LMX example · `nc_get_vars`**

  Check whether `nc_get_vars` succeeded.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_get_vars(ncid varid startp countp stridep ip)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarget.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1173)

  Source: [netcdf.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-929) · [LMX adapter: document.lm2:73479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73479) · [netcdf.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-931) · [LMX adapter: document.lm2:73479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73479)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e8141bdc3075ef89).

  <a id="reading-method-capi_e8141bdc3075ef89"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L73541)

  **Call shape [`nc_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L73541):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_double(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1245)

  Source: [netcdf.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1561) · [LMX adapter: document.lm2:73524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73524) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e4caa6fa01973266).

  <a id="reading-method-capi_e4caa6fa01973266"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L73563)

  **Call shape [`nc_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L73563):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_float(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1236)

  Source: [netcdf.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1551) · [LMX adapter: document.lm2:73546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73546) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1845a114802777ea).

  <a id="reading-method-capi_1845a114802777ea"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L73585)

  **Call shape [`nc_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L73585):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_int(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1218)

  Source: [netcdf.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1531) · [LMX adapter: document.lm2:73568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73568) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d19971c7e7214344).

  <a id="reading-method-capi_d19971c7e7214344"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L73607)

  **Call shape [`nc_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L73607):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_long(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1227)

  Source: [netcdf.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1541) · [LMX adapter: document.lm2:73590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73590) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c13c95162afa149c).

  <a id="reading-method-capi_c13c95162afa149c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L73629)

  **Call shape [`nc_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L73629):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_longlong(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1281)

  Source: [netcdf.h:1591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1591) · [LMX adapter: document.lm2:73612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73612) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_36a7308548d207f3).

  <a id="reading-method-capi_36a7308548d207f3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L73673)

  **Call shape [`nc_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L73673):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_schar(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1191)

  Source: [netcdf.h:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1511) · [LMX adapter: document.lm2:73656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73656) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_58d87e7f678ae7f5).

  <a id="reading-method-capi_58d87e7f678ae7f5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L73695)

  **Call shape [`nc_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L73695):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_short(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1209)

  Source: [netcdf.h:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1521) · [LMX adapter: document.lm2:73678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73678) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_347db1c0a940bbd1).

  <a id="reading-method-capi_347db1c0a940bbd1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_string`](../../docs/core_catalog/bindings/document.lm2#L73651)

  **Call shape [`nc_get_vars_string`](../../docs/core_catalog/bindings/document.lm2#L73651):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_string(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1299)

  Source: [netcdf.h:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1611) · [LMX adapter: document.lm2:73634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73634) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_04dde6303bfd1f60).

  <a id="reading-method-capi_04dde6303bfd1f60"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L73519)

  **Call shape [`nc_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L73519):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_text(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1182)

  Source: [netcdf.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1491) · [LMX adapter: document.lm2:73502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73502) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_82968208d987a89c).

  <a id="reading-method-capi_82968208d987a89c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73717)

  **Call shape [`nc_get_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73717):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1254)

  Source: [netcdf.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1925) · [LMX adapter: document.lm2:73700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73700) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c9a4fbb445eaa706).

  <a id="reading-method-capi_c9a4fbb445eaa706"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L73731)

  **Call shape [`nc_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L73731):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_uchar(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1200)

  Source: [netcdf.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1501) · [LMX adapter: document.lm2:73700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73700) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_88360c96f22d26c3).

  <a id="reading-method-capi_88360c96f22d26c3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L73753)

  **Call shape [`nc_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L73753):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_uint(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1272)

  Source: [netcdf.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1581) · [LMX adapter: document.lm2:73736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73736) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d7b6dd899aa1e69a).

  <a id="reading-method-capi_d7b6dd899aa1e69a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73775)

  **Call shape [`nc_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73775):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1290)

  Source: [netcdf.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1601) · [LMX adapter: document.lm2:73758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73758) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fc05a12022fe9283).

  <a id="reading-method-capi_fc05a12022fe9283"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L73797)

  **Call shape [`nc_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L73797):**

  ```lm2
  document.netcdf\netcdf\nc_get_vars_ushort(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1263)

  Source: [netcdf.h:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1571) · [LMX adapter: document.lm2:73780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73780) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8d4803545d2cb362).

  <a id="reading-method-capi_8d4803545d2cb362"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars`](../../docs/core_catalog/bindings/document.lm2#L85931)

  **Call shape [`ncmpi_get_vars`](../../docs/core_catalog/bindings/document.lm2#L85931):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars(input_ncid input_varid input_start input_count input_stride input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1672) · [LMX adapter: document.lm2:85910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85910) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_037f8a0d1d9f0aac).

  <a id="reading-method-capi_037f8a0d1d9f0aac"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_all`](../../docs/core_catalog/bindings/document.lm2#L85948)

  **Call shape [`ncmpi_get_vars_all`](../../docs/core_catalog/bindings/document.lm2#L85948):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_all(input_ncid input_varid input_start input_count input_stride input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1676) · [LMX adapter: document.lm2:85910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85910) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_881e15e2b0ce21e9).

  <a id="reading-method-capi_881e15e2b0ce21e9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L83992)

  **Call shape [`ncmpi_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L83992):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_double(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1718) · [LMX adapter: document.lm2:83977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83977) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fee0660f64bb0052).

  <a id="reading-method-capi_fee0660f64bb0052"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L84005)

  **Call shape [`ncmpi_get_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L84005):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_double_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1721) · [LMX adapter: document.lm2:83977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83977) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b13c9a3e40186bca).

  <a id="reading-method-capi_b13c9a3e40186bca"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84025)

  **Call shape [`ncmpi_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84025):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_float(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1711) · [LMX adapter: document.lm2:84010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84010) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_965ee5f2a159a299).

  <a id="reading-method-capi_965ee5f2a159a299"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L84038)

  **Call shape [`ncmpi_get_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L84038):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_float_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1714) · [LMX adapter: document.lm2:84010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84010) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8c0ca5f061e378d1).

  <a id="reading-method-capi_8c0ca5f061e378d1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L84058)

  **Call shape [`ncmpi_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L84058):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_int(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1704) · [LMX adapter: document.lm2:84043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84043) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5ecd7a15cd428605).

  <a id="reading-method-capi_5ecd7a15cd428605"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L84071)

  **Call shape [`ncmpi_get_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L84071):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_int_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1707) · [LMX adapter: document.lm2:84043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84043) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fb9307434fde394d).

  <a id="reading-method-capi_fb9307434fde394d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L84091)

  **Call shape [`ncmpi_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L84091):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_long(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1809) · [LMX adapter: document.lm2:84076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84076) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1b1ba5d33b09ffde).

  <a id="reading-method-capi_1b1ba5d33b09ffde"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L84104)

  **Call shape [`ncmpi_get_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L84104):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_long_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1813) · [LMX adapter: document.lm2:84076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84076) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bd88e04ba3ca5dd6).

  <a id="reading-method-capi_bd88e04ba3ca5dd6"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L85892)

  **Call shape [`ncmpi_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L85892):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_longlong(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1725) · [LMX adapter: document.lm2:85877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85877) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_47031b4f3fd8a3cf).

  <a id="reading-method-capi_47031b4f3fd8a3cf"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L85905)

  **Call shape [`ncmpi_get_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L85905):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_longlong_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1729) · [LMX adapter: document.lm2:85877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85877) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_eefc6c6172a33048).

  <a id="reading-method-capi_eefc6c6172a33048"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L84124)

  **Call shape [`ncmpi_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L84124):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_schar(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1681) · [LMX adapter: document.lm2:84109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84109) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_65842e59410aade4).

  <a id="reading-method-capi_65842e59410aade4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L84137)

  **Call shape [`ncmpi_get_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L84137):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_schar_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1685) · [LMX adapter: document.lm2:84109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84109) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea73c0363e146589).

  <a id="reading-method-capi_ea73c0363e146589"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L84157)

  **Call shape [`ncmpi_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L84157):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_short(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1697) · [LMX adapter: document.lm2:84142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84142) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_91ef83b1f600dd30).

  <a id="reading-method-capi_91ef83b1f600dd30"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L84170)

  **Call shape [`ncmpi_get_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L84170):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_short_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1700) · [LMX adapter: document.lm2:84142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84142) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f5b2f0aa8d67269e).

  <a id="reading-method-capi_f5b2f0aa8d67269e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L83959)

  **Call shape [`ncmpi_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L83959):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_text(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1690) · [LMX adapter: document.lm2:83944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83944) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6f4fbcaaeb81e0f0).

  <a id="reading-method-capi_6f4fbcaaeb81e0f0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L83972)

  **Call shape [`ncmpi_get_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L83972):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_text_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1693) · [LMX adapter: document.lm2:83944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83944) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c603d2b3dedce4be).

  <a id="reading-method-capi_c603d2b3dedce4be"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L84190)

  **Call shape [`ncmpi_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L84190):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_uchar(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1782) · [LMX adapter: document.lm2:84175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84175) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_95337bf8bfac4a2d).

  <a id="reading-method-capi_95337bf8bfac4a2d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84203)

  **Call shape [`ncmpi_get_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84203):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_uchar_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1786) · [LMX adapter: document.lm2:84175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84175) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5b646d372a9729b4).

  <a id="reading-method-capi_5b646d372a9729b4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L84223)

  **Call shape [`ncmpi_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L84223):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_uint(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1800) · [LMX adapter: document.lm2:84208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84208) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9473003d3de9b053).

  <a id="reading-method-capi_9473003d3de9b053"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L84236)

  **Call shape [`ncmpi_get_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L84236):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_uint_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1804) · [LMX adapter: document.lm2:84208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84208) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_80bfee7484ae6971).

  <a id="reading-method-capi_80bfee7484ae6971"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84530)

  **Call shape [`ncmpi_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84530):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_ulonglong(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1818) · [LMX adapter: document.lm2:84515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84515) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_015f1803f76c661e).

  <a id="reading-method-capi_015f1803f76c661e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84543)

  **Call shape [`ncmpi_get_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84543):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_ulonglong_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1822) · [LMX adapter: document.lm2:84515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84515) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b2da4cfcd6c6adf1).

  <a id="reading-method-capi_b2da4cfcd6c6adf1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L84256)

  **Call shape [`ncmpi_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L84256):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_ushort(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1791) · [LMX adapter: document.lm2:84241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84241) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0fd8a79ac5d8e9a0).

  <a id="reading-method-capi_0fd8a79ac5d8e9a0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L84269)

  **Call shape [`ncmpi_get_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L84269):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_vars_ushort_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1795) · [LMX adapter: document.lm2:84241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84241) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_20af33bff8f98ac3).

  <a id="reading-method-capi_20af33bff8f98ac3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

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

- [`document.netcdf\NC_NOTNC3_get_varm`](../../docs/core_catalog/bindings/document.lm2#L73089)

  These functions are for dispatch layers that don't want to implement the deprecated varm functions. They return NC_ENOTNC3.

  **Result:** ::NC_ENOTNC3 Not a netCDF classic format file.

  **Call shape [`NC_NOTNC3_get_varm`](../../docs/core_catalog/bindings/document.lm2#L73089):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC3_get_varm(input_ncid input_varid input_start input_edges input_stride input_imapp input_value0 input_memtype)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function only does anything for netcdf-3 files.

  </details>

  **C implementation:** [dnotnc3.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc3.c&lang=en#line-28)

  Source: [dnotnc3.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc3.c&lang=en#line-12) · [netcdf_dispatch.h.in:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-240) · [LMX adapter: document.lm2:73070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73070)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_89dd6b64e108e650).

  <a id="reading-method-capi_89dd6b64e108e650"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm`](../../docs/core_catalog/bindings/document.lm2#L72464)

  Read mapped slices of an array of values.

  **Call shape [`nc_get_varm`](../../docs/core_catalog/bindings/document.lm2#L72464):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  <a id="worked-capi_4458c297146ec4d4"></a>
  **LMX example · `nc_get_varm`**

  Check whether `nc_get_varm` succeeded.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_get_varm(ncid varid startp countp stridep imapp ip)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarget.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1370)

  Source: [netcdf.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-941) · [LMX adapter: document.lm2:72444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72444) · [netcdf.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-943) · [LMX adapter: document.lm2:72444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72444)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4458c297146ec4d4).

  <a id="reading-method-capi_4458c297146ec4d4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L72488)

  **Call shape [`nc_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L72488):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_double(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1432)

  Source: [netcdf.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1694) · [LMX adapter: document.lm2:72469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72469) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_65eca8f57e721b99).

  <a id="reading-method-capi_65eca8f57e721b99"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L72931)

  **Call shape [`nc_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L72931):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_float(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1423)

  Source: [netcdf.h:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1684) · [LMX adapter: document.lm2:72912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72912) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cb3fb1868cd5bc30).

  <a id="reading-method-capi_cb3fb1868cd5bc30"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L73002)

  **Call shape [`nc_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L73002):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_int(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1405)

  Source: [netcdf.h:1664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1664) · [LMX adapter: document.lm2:72983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72983) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6bd5b192cf92721f).

  <a id="reading-method-capi_6bd5b192cf92721f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L72632)

  **Call shape [`nc_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L72632):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_long(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1414)

  Source: [netcdf.h:1674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1674) · [LMX adapter: document.lm2:72613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72613) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_067c28d5a699a2f3).

  <a id="reading-method-capi_067c28d5a699a2f3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L73113)

  **Call shape [`nc_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L73113):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_longlong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1471)

  Source: [netcdf.h:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1724) · [LMX adapter: document.lm2:73094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73094) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9378fae2c103d6ae).

  <a id="reading-method-capi_9378fae2c103d6ae"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L72907)

  **Call shape [`nc_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L72907):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_schar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1378)

  Source: [netcdf.h:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1644) · [LMX adapter: document.lm2:72888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72888) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5ece48cf4cf9cdd5).

  <a id="reading-method-capi_5ece48cf4cf9cdd5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L73474)

  **Call shape [`nc_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L73474):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_short(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1397)

  Source: [netcdf.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1654) · [LMX adapter: document.lm2:73455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73455) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_15a4540577edb28e).

  <a id="reading-method-capi_15a4540577edb28e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_string`](../../docs/core_catalog/bindings/document.lm2#L72837)

  **Call shape [`nc_get_varm_string`](../../docs/core_catalog/bindings/document.lm2#L72837):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_string(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1499)

  Source: [netcdf.h:1744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1744) · [LMX adapter: document.lm2:72818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72818) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_599fe5c498abfbc8).

  <a id="reading-method-capi_599fe5c498abfbc8"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L72512)

  **Call shape [`nc_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L72512):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_text(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1490)

  Source: [netcdf.h:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1624) · [LMX adapter: document.lm2:72493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72493) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_107aaa0b2bced2db).

  <a id="reading-method-capi_107aaa0b2bced2db"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L72750)

  **Call shape [`nc_get_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L72750):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1441)

  Source: [netcdf.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1933) · [LMX adapter: document.lm2:72731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72731) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_77df858f1fe6fa2a).

  <a id="reading-method-capi_77df858f1fe6fa2a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L72766)

  **Call shape [`nc_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L72766):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_uchar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1388)

  Source: [netcdf.h:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1634) · [LMX adapter: document.lm2:72731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72731) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_06d98ccb64ba8278).

  <a id="reading-method-capi_06d98ccb64ba8278"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L72584)

  **Call shape [`nc_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L72584):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_uint(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1461)

  Source: [netcdf.h:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1714) · [LMX adapter: document.lm2:72565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72565) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_327b279bf2da909e).

  <a id="reading-method-capi_327b279bf2da909e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72560)

  **Call shape [`nc_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72560):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1480)

  Source: [netcdf.h:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1734) · [LMX adapter: document.lm2:72541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72541) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4ff5f4fe763c0a75).

  <a id="reading-method-capi_4ff5f4fe763c0a75"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L72703)

  **Call shape [`nc_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L72703):**

  ```lm2
  document.netcdf\netcdf\nc_get_varm_ushort(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1451)

  Source: [netcdf.h:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1704) · [LMX adapter: document.lm2:72684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72684) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b975e91eb6f251a3).

  <a id="reading-method-capi_b975e91eb6f251a3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm`](../../docs/core_catalog/bindings/document.lm2#L85733)

  **Call shape [`ncmpi_get_varm`](../../docs/core_catalog/bindings/document.lm2#L85733):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1907) · [LMX adapter: document.lm2:85710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85710) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0cde8682920ca1da).

  <a id="reading-method-capi_0cde8682920ca1da"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_all`](../../docs/core_catalog/bindings/document.lm2#L85752)

  **Call shape [`ncmpi_get_varm_all`](../../docs/core_catalog/bindings/document.lm2#L85752):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1912) · [LMX adapter: document.lm2:85710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85710) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_229786e3f0b33916).

  <a id="reading-method-capi_229786e3f0b33916"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L86043)

  **Call shape [`ncmpi_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L86043):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1963) · [LMX adapter: document.lm2:86026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86026) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7f8dbd418d48ec2e).

  <a id="reading-method-capi_7f8dbd418d48ec2e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L86058)

  **Call shape [`ncmpi_get_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L86058):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_double_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1967) · [LMX adapter: document.lm2:86026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86026) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ebdc7e6c9d1d746).

  <a id="reading-method-capi_9ebdc7e6c9d1d746"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85548)

  **Call shape [`ncmpi_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85548):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1954) · [LMX adapter: document.lm2:85531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85531) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f3682410e2c32654).

  <a id="reading-method-capi_f3682410e2c32654"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L85563)

  **Call shape [`ncmpi_get_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L85563):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_float_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1958) · [LMX adapter: document.lm2:85531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85531) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8627485bb4fe2912).

  <a id="reading-method-capi_8627485bb4fe2912"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L84678)

  **Call shape [`ncmpi_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L84678):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1945) · [LMX adapter: document.lm2:84661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84661) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_21569cd3ff506e8e).

  <a id="reading-method-capi_21569cd3ff506e8e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L84693)

  **Call shape [`ncmpi_get_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L84693):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_int_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1949) · [LMX adapter: document.lm2:84661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84661) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c22c264d39230c9c).

  <a id="reading-method-capi_c22c264d39230c9c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86615)

  **Call shape [`ncmpi_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86615):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2056) · [LMX adapter: document.lm2:86598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86598) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a9f826adc656f609).

  <a id="reading-method-capi_a9f826adc656f609"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L86630)

  **Call shape [`ncmpi_get_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L86630):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_long_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2060) · [LMX adapter: document.lm2:86598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86598) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4f15d5a21f041c99).

  <a id="reading-method-capi_4f15d5a21f041c99"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L86976)

  **Call shape [`ncmpi_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L86976):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1972) · [LMX adapter: document.lm2:86959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86959) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7f449cbe917dd419).

  <a id="reading-method-capi_7f449cbe917dd419"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L86991)

  **Call shape [`ncmpi_get_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L86991):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_longlong_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1976) · [LMX adapter: document.lm2:86959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86959) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3dec4efe11f8c513).

  <a id="reading-method-capi_3dec4efe11f8c513"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L87237)

  **Call shape [`ncmpi_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L87237):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1918) · [LMX adapter: document.lm2:87220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87220) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_afe4a04890a1268d).

  <a id="reading-method-capi_afe4a04890a1268d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L87252)

  **Call shape [`ncmpi_get_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L87252):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_schar_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1922) · [LMX adapter: document.lm2:87220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87220) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c1bd9f8f7a242143).

  <a id="reading-method-capi_c1bd9f8f7a242143"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L85010)

  **Call shape [`ncmpi_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L85010):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1936) · [LMX adapter: document.lm2:84993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84993) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c6a888f0b39545e4).

  <a id="reading-method-capi_c6a888f0b39545e4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L85025)

  **Call shape [`ncmpi_get_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L85025):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_short_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1940) · [LMX adapter: document.lm2:84993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84993) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed42121a5081819e).

  <a id="reading-method-capi_ed42121a5081819e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L87200)

  **Call shape [`ncmpi_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L87200):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1927) · [LMX adapter: document.lm2:87183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87183) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bb209dcabfd79dfa).

  <a id="reading-method-capi_bb209dcabfd79dfa"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L87215)

  **Call shape [`ncmpi_get_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L87215):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_text_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1931) · [LMX adapter: document.lm2:87183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87183) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_255bbcce4a607080).

  <a id="reading-method-capi_255bbcce4a607080"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L86799)

  **Call shape [`ncmpi_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L86799):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2029) · [LMX adapter: document.lm2:86782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86782) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dcc8833bce5b585c).

  <a id="reading-method-capi_dcc8833bce5b585c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L86814)

  **Call shape [`ncmpi_get_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L86814):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_uchar_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2033) · [LMX adapter: document.lm2:86782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86782) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_13d9a1a77a9f0f13).

  <a id="reading-method-capi_13d9a1a77a9f0f13"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L87117)

  **Call shape [`ncmpi_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L87117):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2047) · [LMX adapter: document.lm2:87100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87100) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_81012e68d6eefc0f).

  <a id="reading-method-capi_81012e68d6eefc0f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L87132)

  **Call shape [`ncmpi_get_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L87132):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_uint_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2051) · [LMX adapter: document.lm2:87100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87100) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_47878b0577c41881).

  <a id="reading-method-capi_47878b0577c41881"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84819)

  **Call shape [`ncmpi_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84819):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2065) · [LMX adapter: document.lm2:84802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84802) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7fcaa3d61445c127).

  <a id="reading-method-capi_7fcaa3d61445c127"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84834)

  **Call shape [`ncmpi_get_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84834):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_ulonglong_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2069) · [LMX adapter: document.lm2:84802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84802) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2e05f7943cfff3c9).

  <a id="reading-method-capi_2e05f7943cfff3c9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L84898)

  **Call shape [`ncmpi_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L84898):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2038) · [LMX adapter: document.lm2:84881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84881) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c15aee46846c74b6).

  <a id="reading-method-capi_c15aee46846c74b6"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L84913)

  **Call shape [`ncmpi_get_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L84913):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_varm_ushort_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2042) · [LMX adapter: document.lm2:84881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84881) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_835e41d89a2d35f5).

  <a id="reading-method-capi_835e41d89a2d35f5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varm`](../../docs/core_catalog/bindings/document.lm2#L85594)

  **Call shape [`ncmpi_iget_varm`](../../docs/core_catalog/bindings/document.lm2#L85594):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varm(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:3087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3087) · [LMX adapter: document.lm2:85568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85568) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e88fdc92097d865e).

  <a id="reading-method-capi_e88fdc92097d865e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85810)

  **Call shape [`ncmpi_iget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85810):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3118) · [LMX adapter: document.lm2:85790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85790) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cb107943dc96f2e3).

  <a id="reading-method-capi_cb107943dc96f2e3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L87349)

  **Call shape [`ncmpi_iget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L87349):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3113) · [LMX adapter: document.lm2:87329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87329) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ca0ae2e30040a689).

  <a id="reading-method-capi_ca0ae2e30040a689"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L85834)

  **Call shape [`ncmpi_iget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L85834):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3108) · [LMX adapter: document.lm2:85815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85815) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f081d1e18134523a).

  <a id="reading-method-capi_f081d1e18134523a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86229)

  **Call shape [`ncmpi_iget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86229):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3213) · [LMX adapter: document.lm2:86209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86209) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b1e75104c1bb4e9e).

  <a id="reading-method-capi_b1e75104c1bb4e9e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L85973)

  **Call shape [`ncmpi_iget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L85973):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3123) · [LMX adapter: document.lm2:85953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85953) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ef5ee847a2a12429).

  <a id="reading-method-capi_ef5ee847a2a12429"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L87399)

  **Call shape [`ncmpi_iget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L87399):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3093) · [LMX adapter: document.lm2:87379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87379) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3ed3149c40b6c7c4).

  <a id="reading-method-capi_3ed3149c40b6c7c4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86021)

  **Call shape [`ncmpi_iget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86021):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3103) · [LMX adapter: document.lm2:86001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86001) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7fbaff516abb32d7).

  <a id="reading-method-capi_7fbaff516abb32d7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86560)

  **Call shape [`ncmpi_iget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86560):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3098) · [LMX adapter: document.lm2:86540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86540) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b7bc9df631c1271b).

  <a id="reading-method-capi_b7bc9df631c1271b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L85242)

  **Call shape [`ncmpi_iget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L85242):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3198) · [LMX adapter: document.lm2:85222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85222) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0c07a77093440a04).

  <a id="reading-method-capi_0c07a77093440a04"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L87374)

  **Call shape [`ncmpi_iget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L87374):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3208) · [LMX adapter: document.lm2:87354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87354) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_80840096d7302afa).

  <a id="reading-method-capi_80840096d7302afa"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86535)

  **Call shape [`ncmpi_iget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86535):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3218) · [LMX adapter: document.lm2:86515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86515) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b00e63d9df45c2c7).

  <a id="reading-method-capi_b00e63d9df45c2c7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86291)

  **Call shape [`ncmpi_iget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86291):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3203) · [LMX adapter: document.lm2:86271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86271) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3149ab4e5be47dd1).

  <a id="reading-method-capi_3149ab4e5be47dd1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Whole variables

PnetCDF _all variants are collective; iget/iput return requests for later completion.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `ip` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document.netcdf\NC_NOTNC4_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L75461)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L75461):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_get_var_chunk_cache(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [dnotnc4.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-474)

  Source: [dnotnc4.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-461) · [netcdf_dispatch.h.in:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-219) · [LMX adapter: document.lm2:75448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75448)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_dd43b7680f3ed37a).

  <a id="reading-method-capi_dd43b7680f3ed37a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var`](../../docs/core_catalog/bindings/document.lm2#L74827)

  Read entire var of any type.

  **Call shape [`nc_get_var`](../../docs/core_catalog/bindings/document.lm2#L74827):**

  ```lm2
  document.netcdf\netcdf\nc_get_var(input_ncid input_varid input_ip)
  ```

  <a id="worked-capi_80ad593fed319566"></a>
  **LMX example · `nc_get_var`**

  Check whether `nc_get_var` succeeded.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_get_var(ncid varid ip), succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarget.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1038)

  Source: [netcdf.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-900) · [LMX adapter: document.lm2:74817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74817) · [netcdf.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-902) · [LMX adapter: document.lm2:74817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74817)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_80ad593fed319566).

  <a id="reading-method-capi_80ad593fed319566"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L75484)

  Get the per-variable cache size, nelems, and preemption policy.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_ESTRICTNC3 Attempting netcdf-4 operation on strict nc3
  netcdf-4 file.
  ::NC_EINVAL Invalid input

  **Call shape [`nc_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L75484):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_chunk_cache(input_ncid input_varid input_sizep input_nelemsp input_preemptionp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the per-variable chunk cache settings from the HDF5
  layer. These settings may be changed with nc_set_var_chunk_cache().

  See nc_set_chunk_cache() for a full discussion of these settings.

  </details>

  **C implementation:** [dvar.c:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-1439)

  Source: [dvar.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-1408) · [netcdf.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1043) · [LMX adapter: document.lm2:75465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75465)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0cfa80e658569fcf).

  <a id="reading-method-capi_0cfa80e658569fcf"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L75028)

  **Call shape [`nc_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L75028):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_double(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1086)

  Source: [netcdf.h:1797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1797) · [LMX adapter: document.lm2:75019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75019) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5bfe1173aa04125f).

  <a id="reading-method-capi_5bfe1173aa04125f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L75042)

  **Call shape [`nc_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L75042):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_float(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1080)

  Source: [netcdf.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1791) · [LMX adapter: document.lm2:75033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75033) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e499176b4a2eccae).

  <a id="reading-method-capi_e499176b4a2eccae"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L75133)

  **Call shape [`nc_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L75133):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_int(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1068)

  Source: [netcdf.h:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1779) · [LMX adapter: document.lm2:75124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75124) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fc94b88ea2f4b979).

  <a id="reading-method-capi_fc94b88ea2f4b979"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L75342)

  **Call shape [`nc_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L75342):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_long(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1074)

  Source: [netcdf.h:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1785) · [LMX adapter: document.lm2:75333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75333) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_47bb6c12512e554c).

  <a id="reading-method-capi_47bb6c12512e554c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L75356)

  **Call shape [`nc_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L75356):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_longlong(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1110)

  Source: [netcdf.h:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1815) · [LMX adapter: document.lm2:75347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75347) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7a1a4eb4141ecbd2).

  <a id="reading-method-capi_7a1a4eb4141ecbd2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L75400)

  **Call shape [`nc_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L75400):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_schar(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1050)

  Source: [netcdf.h:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1767) · [LMX adapter: document.lm2:75391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75391) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5358a5d57f6227b7).

  <a id="reading-method-capi_5358a5d57f6227b7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L75414)

  **Call shape [`nc_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L75414):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_short(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1062)

  Source: [netcdf.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1773) · [LMX adapter: document.lm2:75405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75405) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_698b1a72ff375499).

  <a id="reading-method-capi_698b1a72ff375499"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_string`](../../docs/core_catalog/bindings/document.lm2#L75386)

  **Call shape [`nc_get_var_string`](../../docs/core_catalog/bindings/document.lm2#L75386):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_string(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1122)

  Source: [netcdf.h:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1827) · [LMX adapter: document.lm2:75377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75377) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4c13b5150ed48b72).

  <a id="reading-method-capi_4c13b5150ed48b72"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L74927)

  **Call shape [`nc_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L74927):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_text(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1044)

  Source: [netcdf.h:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1755) · [LMX adapter: document.lm2:74918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74918) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0a8e1f39cd7602d7).

  <a id="reading-method-capi_0a8e1f39cd7602d7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L75538)

  **Call shape [`nc_get_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L75538):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_ubyte(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1092)

  Source: [netcdf.h:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1940) · [LMX adapter: document.lm2:75529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75529) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2f8327af9bbf754a).

  <a id="reading-method-capi_2f8327af9bbf754a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L75546)

  **Call shape [`nc_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L75546):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_uchar(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1056)

  Source: [netcdf.h:1761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1761) · [LMX adapter: document.lm2:75529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75529) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_38f54e2d765bda83).

  <a id="reading-method-capi_38f54e2d765bda83"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L75560)

  **Call shape [`nc_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L75560):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_uint(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1104)

  Source: [netcdf.h:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1809) · [LMX adapter: document.lm2:75551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75551) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e1a0c46b2b335657).

  <a id="reading-method-capi_e1a0c46b2b335657"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75597)

  **Call shape [`nc_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75597):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_ulonglong(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1116)

  Source: [netcdf.h:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1821) · [LMX adapter: document.lm2:75588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75588) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fa0821a90e7e11fd).

  <a id="reading-method-capi_fa0821a90e7e11fd"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L75611)

  **Call shape [`nc_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L75611):**

  ```lm2
  document.netcdf\netcdf\nc_get_var_ushort(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1098)

  Source: [netcdf.h:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1803) · [LMX adapter: document.lm2:75602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75602) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4e49869f7a046fd9).

  <a id="reading-method-capi_4e49869f7a046fd9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var`](../../docs/core_catalog/bindings/document.lm2#L82010)

  **Call shape [`ncmpi_get_var`](../../docs/core_catalog/bindings/document.lm2#L82010):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var(input_ncid input_varid input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1304) · [LMX adapter: document.lm2:81996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81996) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_417778e22e681813).

  <a id="reading-method-capi_417778e22e681813"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_all`](../../docs/core_catalog/bindings/document.lm2#L82021)

  **Call shape [`ncmpi_get_var_all`](../../docs/core_catalog/bindings/document.lm2#L82021):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_all(input_ncid input_varid input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1307) · [LMX adapter: document.lm2:81996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81996) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bcacf15c72dde8a7).

  <a id="reading-method-capi_bcacf15c72dde8a7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L88546)

  **Call shape [`ncmpi_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L88546):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_double(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1336) · [LMX adapter: document.lm2:88538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88538) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_64774a8bcf6c90c2).

  <a id="reading-method-capi_64774a8bcf6c90c2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L88553)

  **Call shape [`ncmpi_get_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L88553):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_double_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1338) · [LMX adapter: document.lm2:88538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88538) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_421fa412cf9548ec).

  <a id="reading-method-capi_421fa412cf9548ec"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L88582)

  **Call shape [`ncmpi_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L88582):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_float(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1331) · [LMX adapter: document.lm2:88574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88574) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_deeb923396e41b5e).

  <a id="reading-method-capi_deeb923396e41b5e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L88589)

  **Call shape [`ncmpi_get_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L88589):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_float_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1333) · [LMX adapter: document.lm2:88574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88574) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9157bdf95646650e).

  <a id="reading-method-capi_9157bdf95646650e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L88655)

  **Call shape [`ncmpi_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L88655):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_int(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1326) · [LMX adapter: document.lm2:88647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88647) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9a51ddcb261bbe96).

  <a id="reading-method-capi_9a51ddcb261bbe96"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L88662)

  **Call shape [`ncmpi_get_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L88662):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_int_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1328) · [LMX adapter: document.lm2:88647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88647) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2f8d9e8f0bdc1410).

  <a id="reading-method-capi_2f8d9e8f0bdc1410"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L93608)

  **Call shape [`ncmpi_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L93608):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_long(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1389) · [LMX adapter: document.lm2:93600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93600) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_177b786d0a79d78a).

  <a id="reading-method-capi_177b786d0a79d78a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L93615)

  **Call shape [`ncmpi_get_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L93615):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_long_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1391) · [LMX adapter: document.lm2:93600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93600) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b33212d1010984a2).

  <a id="reading-method-capi_b33212d1010984a2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L93644)

  **Call shape [`ncmpi_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L93644):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_longlong(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1341) · [LMX adapter: document.lm2:93636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93636) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_26a45c3fdc9bb8f7).

  <a id="reading-method-capi_26a45c3fdc9bb8f7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L93651)

  **Call shape [`ncmpi_get_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L93651):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_longlong_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1343) · [LMX adapter: document.lm2:93636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93636) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_90dc7ebb03c0454c).

  <a id="reading-method-capi_90dc7ebb03c0454c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93735)

  **Call shape [`ncmpi_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93735):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_schar(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1316) · [LMX adapter: document.lm2:93727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93727) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ac40a6872136e74d).

  <a id="reading-method-capi_ac40a6872136e74d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93742)

  **Call shape [`ncmpi_get_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93742):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_schar_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1318) · [LMX adapter: document.lm2:93727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93727) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a34978dec666a423).

  <a id="reading-method-capi_a34978dec666a423"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L93771)

  **Call shape [`ncmpi_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L93771):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_short(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1321) · [LMX adapter: document.lm2:93763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93763) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5af84fe96c543ae7).

  <a id="reading-method-capi_5af84fe96c543ae7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L93778)

  **Call shape [`ncmpi_get_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L93778):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_short_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1323) · [LMX adapter: document.lm2:93763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93763) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d62283652b18fbc2).

  <a id="reading-method-capi_d62283652b18fbc2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L82068)

  **Call shape [`ncmpi_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L82068):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_text(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1311) · [LMX adapter: document.lm2:82060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82060) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cf1dff04ee785108).

  <a id="reading-method-capi_cf1dff04ee785108"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L82075)

  **Call shape [`ncmpi_get_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L82075):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_text_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1313) · [LMX adapter: document.lm2:82060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82060) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_63e1c96e55d86844).

  <a id="reading-method-capi_63e1c96e55d86844"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93807)

  **Call shape [`ncmpi_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93807):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_uchar(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1374) · [LMX adapter: document.lm2:93799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93799) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4abea0ef97a00a92).

  <a id="reading-method-capi_4abea0ef97a00a92"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L93814)

  **Call shape [`ncmpi_get_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L93814):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_uchar_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1376) · [LMX adapter: document.lm2:93799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93799) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bba11f10cd2c19cc).

  <a id="reading-method-capi_bba11f10cd2c19cc"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93843)

  **Call shape [`ncmpi_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93843):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_uint(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1384) · [LMX adapter: document.lm2:93835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93835) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6e111c7c1ea1e465).

  <a id="reading-method-capi_6e111c7c1ea1e465"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L93850)

  **Call shape [`ncmpi_get_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L93850):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_uint_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1386) · [LMX adapter: document.lm2:93835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93835) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9976dbd4deb86827).

  <a id="reading-method-capi_9976dbd4deb86827"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93879)

  **Call shape [`ncmpi_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93879):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_ulonglong(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1394) · [LMX adapter: document.lm2:93871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93871) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1a3ae95b294e01a1).

  <a id="reading-method-capi_1a3ae95b294e01a1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L93886)

  **Call shape [`ncmpi_get_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L93886):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_ulonglong_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1396) · [LMX adapter: document.lm2:93871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93871) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_67f1dd68a449c9c8).

  <a id="reading-method-capi_67f1dd68a449c9c8"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93915)

  **Call shape [`ncmpi_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93915):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_ushort(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1379) · [LMX adapter: document.lm2:93907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93907) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_08e67c11833cee9e).

  <a id="reading-method-capi_08e67c11833cee9e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_get_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93922)

  **Call shape [`ncmpi_get_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93922):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_var_ushort_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1381) · [LMX adapter: document.lm2:93907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93907) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_53474226b103c33b).

  <a id="reading-method-capi_53474226b103c33b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var`](../../docs/core_catalog/bindings/document.lm2#L82043)

  **Call shape [`ncmpi_iget_var`](../../docs/core_catalog/bindings/document.lm2#L82043):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var(input_ncid input_varid input_ip input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2563) · [LMX adapter: document.lm2:82026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82026) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea39df38e72b3034).

  <a id="reading-method-capi_ea39df38e72b3034"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var_double`](../../docs/core_catalog/bindings/document.lm2#L88569)

  **Call shape [`ncmpi_iget_var_double`](../../docs/core_catalog/bindings/document.lm2#L88569):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var_double(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2582) · [LMX adapter: document.lm2:88558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88558) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_92bf6a4af16d484e).

  <a id="reading-method-capi_92bf6a4af16d484e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var_float`](../../docs/core_catalog/bindings/document.lm2#L88605)

  **Call shape [`ncmpi_iget_var_float`](../../docs/core_catalog/bindings/document.lm2#L88605):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var_float(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2579) · [LMX adapter: document.lm2:88594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88594) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3609806d99f95bb2).

  <a id="reading-method-capi_3609806d99f95bb2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var_int`](../../docs/core_catalog/bindings/document.lm2#L93176)

  **Call shape [`ncmpi_iget_var_int`](../../docs/core_catalog/bindings/document.lm2#L93176):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var_int(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2576) · [LMX adapter: document.lm2:93166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93166) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8497842c7fc990f2).

  <a id="reading-method-capi_8497842c7fc990f2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var_long`](../../docs/core_catalog/bindings/document.lm2#L93631)

  **Call shape [`ncmpi_iget_var_long`](../../docs/core_catalog/bindings/document.lm2#L93631):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var_long(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2641) · [LMX adapter: document.lm2:93620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93620) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_15f99c8cc446235e).

  <a id="reading-method-capi_15f99c8cc446235e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L93667)

  **Call shape [`ncmpi_iget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L93667):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var_longlong(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2585) · [LMX adapter: document.lm2:93656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93656) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7b5a55ade35c41e3).

  <a id="reading-method-capi_7b5a55ade35c41e3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93758)

  **Call shape [`ncmpi_iget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93758):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var_schar(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2567) · [LMX adapter: document.lm2:93747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93747) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_471884245d7086e5).

  <a id="reading-method-capi_471884245d7086e5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var_short`](../../docs/core_catalog/bindings/document.lm2#L93794)

  **Call shape [`ncmpi_iget_var_short`](../../docs/core_catalog/bindings/document.lm2#L93794):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var_short(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2573) · [LMX adapter: document.lm2:93783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93783) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_221108e6ca89a12a).

  <a id="reading-method-capi_221108e6ca89a12a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var_text`](../../docs/core_catalog/bindings/document.lm2#L82118)

  **Call shape [`ncmpi_iget_var_text`](../../docs/core_catalog/bindings/document.lm2#L82118):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var_text(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2570) · [LMX adapter: document.lm2:82107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82107) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7d347a7964cae941).

  <a id="reading-method-capi_7d347a7964cae941"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93830)

  **Call shape [`ncmpi_iget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93830):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var_uchar(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2632) · [LMX adapter: document.lm2:93819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93819) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8f4c21d38c8fc9eb).

  <a id="reading-method-capi_8f4c21d38c8fc9eb"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93866)

  **Call shape [`ncmpi_iget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93866):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var_uint(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2638) · [LMX adapter: document.lm2:93855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93855) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_60eb570226dc37db).

  <a id="reading-method-capi_60eb570226dc37db"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93902)

  **Call shape [`ncmpi_iget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93902):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var_ulonglong(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2644) · [LMX adapter: document.lm2:93891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93891) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7dfb07dfb7f88900).

  <a id="reading-method-capi_7dfb07dfb7f88900"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncmpi_iget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93938)

  **Call shape [`ncmpi_iget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93938):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_var_ushort(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2635) · [LMX adapter: document.lm2:93927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93927) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cb73e696a581c63f).

  <a id="reading-method-capi_cb73e696a581c63f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Variable-length data, caches and format interfaces

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `typeid1` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `vlen_element`, `len`, `data`, `typeid1` | A variable-length value, its element count and data. get_vlen_element reads its contents; put_vlen_element constructs a value of the given type. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | In NC_NOTNC4_get/put_vlen_element signatures, arg1–5 corresponds to ncid, typeid1, vlen_element, len and data. Get takes len as result storage; put takes it as an element count. |

- [`document.netcdf\NC_NOTNC4_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74681)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74681):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_get_vlen_element(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <a id="worked-capi_e0c5f9110dca339a"></a>
  **LMX example · `NC_NOTNC4_get_vlen_element`**

  Test a request for a variable-length element through a dispatch table without netCDF-4 support.

  ```lm2
  int:
      status := document.netcdf\netcdf\NC_NOTNC4_get_vlen_element(fileId typeId element lengthAddress buffer)
      unsupported := status = -111
  ```

  This function always returns `NC_ENOTNC4`, whose value is −111. It writes no data to the output buffer.

  **C implementation:** [dnotnc4.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-436)

  Source: [dnotnc4.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-423) · [netcdf_dispatch.h.in:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-208) · [LMX adapter: document.lm2:74667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74667)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e0c5f9110dca339a).

  <a id="reading-method-capi_e0c5f9110dca339a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74699)

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74699):**

  ```lm2
  document.netcdf\netcdf\nc_get_vlen_element(input_ncid input_typeid1 input_vlen_element input_len input_data)
  ```

  **C implementation:** [dvlen.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-178)

  Source: [dvlen.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-158) · [netcdf.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-835) · [LMX adapter: document.lm2:74685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74685)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2cb7f0194e63ae30).

  <a id="reading-method-capi_2cb7f0194e63ae30"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
