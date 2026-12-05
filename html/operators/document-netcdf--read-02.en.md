# Reading variables — 2

Reading variables — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L83783) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L93103) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-read"></a>
## Reading variables

The family selects the read region: var reads a whole variable, var1 one element, vara a rectangular block, vars a strided block, and varm a block with a memory mapping. A type suffix selects the result representation.

### Multiple variables or regions

varn describes multiple rectangular regions, vard uses an MPI datatype, and mget/mput process multiple variables.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `bufs`, `ip` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `num`, `varids`, `starts`, `counts` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `strides`, `imaps` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcounts`, `datatypes` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\ncmpi_iget_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L109175)
- [`document\netcdf\ncmpi_iget_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109176)
- [`document\netcdf\ncmpi_iget_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L109177)
- [`document\netcdf\ncmpi_mget_var`](../../docs/core_catalog/bindings/document.lm2#L109314)
- [`document\netcdf\ncmpi_mget_var1`](../../docs/core_catalog/bindings/document.lm2#L109315)
- [`document\netcdf\ncmpi_mget_var1_all`](../../docs/core_catalog/bindings/document.lm2#L109316)
- [`document\netcdf\ncmpi_mget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L109317)
- [`document\netcdf\ncmpi_mget_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L109318)
- [`document\netcdf\ncmpi_mget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L109319)
- [`document\netcdf\ncmpi_mget_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L109320)
- [`document\netcdf\ncmpi_mget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L109321)
- [`document\netcdf\ncmpi_mget_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L109322)
- [`document\netcdf\ncmpi_mget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L109323)
- [`document\netcdf\ncmpi_mget_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L109324)
- [`document\netcdf\ncmpi_mget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L109325)
- [`document\netcdf\ncmpi_mget_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L109326)
- [`document\netcdf\ncmpi_mget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L109327)
- [`document\netcdf\ncmpi_mget_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L109328)
- [`document\netcdf\ncmpi_mget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L109329)
- [`document\netcdf\ncmpi_mget_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L109330)
- [`document\netcdf\ncmpi_mget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L109331)
- [`document\netcdf\ncmpi_mget_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L109332)
- [`document\netcdf\ncmpi_mget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L109333)
- [`document\netcdf\ncmpi_mget_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L109334)
- [`document\netcdf\ncmpi_mget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L109335)
- [`document\netcdf\ncmpi_mget_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L109336)
- [`document\netcdf\ncmpi_mget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109337)
- [`document\netcdf\ncmpi_mget_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L109338)
- [`document\netcdf\ncmpi_mget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L109339)
- [`document\netcdf\ncmpi_mget_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L109340)
- [`document\netcdf\ncmpi_mget_var_all`](../../docs/core_catalog/bindings/document.lm2#L109341)
- [`document\netcdf\ncmpi_mget_var_double`](../../docs/core_catalog/bindings/document.lm2#L109342)
- [`document\netcdf\ncmpi_mget_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L109343)
- [`document\netcdf\ncmpi_mget_var_float`](../../docs/core_catalog/bindings/document.lm2#L109344)
- [`document\netcdf\ncmpi_mget_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L109345)
- [`document\netcdf\ncmpi_mget_var_int`](../../docs/core_catalog/bindings/document.lm2#L109346)
- [`document\netcdf\ncmpi_mget_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L109347)
- [`document\netcdf\ncmpi_mget_var_long`](../../docs/core_catalog/bindings/document.lm2#L109348)
- [`document\netcdf\ncmpi_mget_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L109349)
- [`document\netcdf\ncmpi_mget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L109350)
- [`document\netcdf\ncmpi_mget_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L109351)
- [`document\netcdf\ncmpi_mget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L109352)
- [`document\netcdf\ncmpi_mget_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L109353)
- [`document\netcdf\ncmpi_mget_var_short`](../../docs/core_catalog/bindings/document.lm2#L109354)
- [`document\netcdf\ncmpi_mget_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L109355)
- [`document\netcdf\ncmpi_mget_var_text`](../../docs/core_catalog/bindings/document.lm2#L109356)
- [`document\netcdf\ncmpi_mget_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L109357)
- [`document\netcdf\ncmpi_mget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L109358)
- [`document\netcdf\ncmpi_mget_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L109359)
- [`document\netcdf\ncmpi_mget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L109360)
- [`document\netcdf\ncmpi_mget_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L109361)
- [`document\netcdf\ncmpi_mget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109362)
- [`document\netcdf\ncmpi_mget_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L109363)
- [`document\netcdf\ncmpi_mget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L109364)
- [`document\netcdf\ncmpi_mget_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L109365)
- [`document\netcdf\ncmpi_mget_vara`](../../docs/core_catalog/bindings/document.lm2#L109366)
- [`document\netcdf\ncmpi_mget_vara_all`](../../docs/core_catalog/bindings/document.lm2#L109367)
- [`document\netcdf\ncmpi_mget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L109368)
- [`document\netcdf\ncmpi_mget_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L109369)
- [`document\netcdf\ncmpi_mget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L109370)
- [`document\netcdf\ncmpi_mget_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L109371)
- [`document\netcdf\ncmpi_mget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L109372)
- [`document\netcdf\ncmpi_mget_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L109373)
- [`document\netcdf\ncmpi_mget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L109374)
- [`document\netcdf\ncmpi_mget_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L109375)
- [`document\netcdf\ncmpi_mget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L109376)
- [`document\netcdf\ncmpi_mget_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L109377)
- [`document\netcdf\ncmpi_mget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L109378)
- [`document\netcdf\ncmpi_mget_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L109379)
- [`document\netcdf\ncmpi_mget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L109380)
- [`document\netcdf\ncmpi_mget_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L109381)
- [`document\netcdf\ncmpi_mget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L109382)
- [`document\netcdf\ncmpi_mget_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L109383)
- [`document\netcdf\ncmpi_mget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L109384)
- [`document\netcdf\ncmpi_mget_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L109385)
- [`document\netcdf\ncmpi_mget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L109386)
- [`document\netcdf\ncmpi_mget_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L109387)
- [`document\netcdf\ncmpi_mget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109388)
- [`document\netcdf\ncmpi_mget_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L109389)
- [`document\netcdf\ncmpi_mget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L109390)
- [`document\netcdf\ncmpi_mget_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L109391)
- [`document\netcdf\ncmpi_mget_varm`](../../docs/core_catalog/bindings/document.lm2#L109392)
- [`document\netcdf\ncmpi_mget_varm_all`](../../docs/core_catalog/bindings/document.lm2#L109393)
- [`document\netcdf\ncmpi_mget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L109394)
- [`document\netcdf\ncmpi_mget_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L109395)
- [`document\netcdf\ncmpi_mget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L109396)
- [`document\netcdf\ncmpi_mget_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L109397)
- [`document\netcdf\ncmpi_mget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L109398)
- [`document\netcdf\ncmpi_mget_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L109399)
- [`document\netcdf\ncmpi_mget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L109400)
- [`document\netcdf\ncmpi_mget_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L109401)
- [`document\netcdf\ncmpi_mget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L109402)
- [`document\netcdf\ncmpi_mget_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L109403)
- [`document\netcdf\ncmpi_mget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L109404)
- [`document\netcdf\ncmpi_mget_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L109405)
- [`document\netcdf\ncmpi_mget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L109406)
- [`document\netcdf\ncmpi_mget_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L109407)
- [`document\netcdf\ncmpi_mget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L109408)
- [`document\netcdf\ncmpi_mget_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L109409)
- [`document\netcdf\ncmpi_mget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L109410)
- [`document\netcdf\ncmpi_mget_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L109411)
- [`document\netcdf\ncmpi_mget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L109412)
- [`document\netcdf\ncmpi_mget_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L109413)
- [`document\netcdf\ncmpi_mget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109414)
- [`document\netcdf\ncmpi_mget_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L109415)
- [`document\netcdf\ncmpi_mget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L109416)
- [`document\netcdf\ncmpi_mget_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L109417)
- [`document\netcdf\ncmpi_mget_vars`](../../docs/core_catalog/bindings/document.lm2#L109418)
- [`document\netcdf\ncmpi_mget_vars_all`](../../docs/core_catalog/bindings/document.lm2#L109419)
- [`document\netcdf\ncmpi_mget_vars_double`](../../docs/core_catalog/bindings/document.lm2#L109420)
- [`document\netcdf\ncmpi_mget_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L109421)
- [`document\netcdf\ncmpi_mget_vars_float`](../../docs/core_catalog/bindings/document.lm2#L109422)
- [`document\netcdf\ncmpi_mget_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L109423)
- [`document\netcdf\ncmpi_mget_vars_int`](../../docs/core_catalog/bindings/document.lm2#L109424)
- [`document\netcdf\ncmpi_mget_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L109425)
- [`document\netcdf\ncmpi_mget_vars_long`](../../docs/core_catalog/bindings/document.lm2#L109426)
- [`document\netcdf\ncmpi_mget_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L109427)
- [`document\netcdf\ncmpi_mget_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L109428)
- [`document\netcdf\ncmpi_mget_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L109429)
- [`document\netcdf\ncmpi_mget_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L109430)
- [`document\netcdf\ncmpi_mget_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L109431)
- [`document\netcdf\ncmpi_mget_vars_short`](../../docs/core_catalog/bindings/document.lm2#L109432)
- [`document\netcdf\ncmpi_mget_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L109433)
- [`document\netcdf\ncmpi_mget_vars_text`](../../docs/core_catalog/bindings/document.lm2#L109434)
- [`document\netcdf\ncmpi_mget_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L109435)
- [`document\netcdf\ncmpi_mget_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L109436)
- [`document\netcdf\ncmpi_mget_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L109437)
- [`document\netcdf\ncmpi_mget_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L109438)
- [`document\netcdf\ncmpi_mget_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L109439)
- [`document\netcdf\ncmpi_mget_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109440)
- [`document\netcdf\ncmpi_mget_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L109441)
- [`document\netcdf\ncmpi_mget_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L109442)
- [`document\netcdf\ncmpi_mget_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L109443)

### Strided blocks

stride selects the distance between adjacent elements along each file dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `ip` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `start`, `count` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stride` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\ncmpi_iget_vars`](../../docs/core_catalog/bindings/document.lm2#L109178)
- [`document\netcdf\ncmpi_iget_vars_double`](../../docs/core_catalog/bindings/document.lm2#L109179)
- [`document\netcdf\ncmpi_iget_vars_float`](../../docs/core_catalog/bindings/document.lm2#L109180)
- [`document\netcdf\ncmpi_iget_vars_int`](../../docs/core_catalog/bindings/document.lm2#L109181)
- [`document\netcdf\ncmpi_iget_vars_long`](../../docs/core_catalog/bindings/document.lm2#L109182)
- [`document\netcdf\ncmpi_iget_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L109183)
- [`document\netcdf\ncmpi_iget_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L109184)
- [`document\netcdf\ncmpi_iget_vars_short`](../../docs/core_catalog/bindings/document.lm2#L109185)
- [`document\netcdf\ncmpi_iget_vars_text`](../../docs/core_catalog/bindings/document.lm2#L109186)
- [`document\netcdf\ncmpi_iget_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L109187)
- [`document\netcdf\ncmpi_iget_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L109188)
- [`document\netcdf\ncmpi_iget_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109189)
- [`document\netcdf\ncmpi_iget_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L109190)

### Variable-length data, caches and format interfaces

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `ip`, `datap` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `startp`, `countp`, `indexp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stridep`, `imapp` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |

- [`document\netcdf\ncrecget`](../../docs/core_catalog/bindings/document.lm2#L109760)
- [`document\netcdf\ncvarget`](../../docs/core_catalog/bindings/document.lm2#L109768)
- [`document\netcdf\ncvarget1`](../../docs/core_catalog/bindings/document.lm2#L109769)
- [`document\netcdf\ncvargetg`](../../docs/core_catalog/bindings/document.lm2#L109770)
- [`document\netcdf\ncvargets`](../../docs/core_catalog/bindings/document.lm2#L109771)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
