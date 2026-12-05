# Reading variables — 2

Reading variables — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L75714) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L84068) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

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

- [`document\netcdf\ncmpi_iget_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L84305)
- [`document\netcdf\ncmpi_iget_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84310)
- [`document\netcdf\ncmpi_iget_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L84315)
- [`document\netcdf\ncmpi_mget_var`](../../docs/core_catalog/bindings/document.lm2#L85278)
- [`document\netcdf\ncmpi_mget_var1`](../../docs/core_catalog/bindings/document.lm2#L85232)
- [`document\netcdf\ncmpi_mget_var1_all`](../../docs/core_catalog/bindings/document.lm2#L85237)
- [`document\netcdf\ncmpi_mget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L88380)
- [`document\netcdf\ncmpi_mget_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L88385)
- [`document\netcdf\ncmpi_mget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L88390)
- [`document\netcdf\ncmpi_mget_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L88395)
- [`document\netcdf\ncmpi_mget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L88400)
- [`document\netcdf\ncmpi_mget_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L88405)
- [`document\netcdf\ncmpi_mget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L88410)
- [`document\netcdf\ncmpi_mget_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L88415)
- [`document\netcdf\ncmpi_mget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L88420)
- [`document\netcdf\ncmpi_mget_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88425)
- [`document\netcdf\ncmpi_mget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L88430)
- [`document\netcdf\ncmpi_mget_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88435)
- [`document\netcdf\ncmpi_mget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L88440)
- [`document\netcdf\ncmpi_mget_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L88445)
- [`document\netcdf\ncmpi_mget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L88450)
- [`document\netcdf\ncmpi_mget_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L88455)
- [`document\netcdf\ncmpi_mget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L88460)
- [`document\netcdf\ncmpi_mget_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88465)
- [`document\netcdf\ncmpi_mget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L88470)
- [`document\netcdf\ncmpi_mget_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88475)
- [`document\netcdf\ncmpi_mget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88480)
- [`document\netcdf\ncmpi_mget_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88485)
- [`document\netcdf\ncmpi_mget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L88490)
- [`document\netcdf\ncmpi_mget_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88495)
- [`document\netcdf\ncmpi_mget_var_all`](../../docs/core_catalog/bindings/document.lm2#L85283)
- [`document\netcdf\ncmpi_mget_var_double`](../../docs/core_catalog/bindings/document.lm2#L89161)
- [`document\netcdf\ncmpi_mget_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L89166)
- [`document\netcdf\ncmpi_mget_var_float`](../../docs/core_catalog/bindings/document.lm2#L89171)
- [`document\netcdf\ncmpi_mget_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L89176)
- [`document\netcdf\ncmpi_mget_var_int`](../../docs/core_catalog/bindings/document.lm2#L89181)
- [`document\netcdf\ncmpi_mget_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L89186)
- [`document\netcdf\ncmpi_mget_var_long`](../../docs/core_catalog/bindings/document.lm2#L89191)
- [`document\netcdf\ncmpi_mget_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L89196)
- [`document\netcdf\ncmpi_mget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L89201)
- [`document\netcdf\ncmpi_mget_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89206)
- [`document\netcdf\ncmpi_mget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L89211)
- [`document\netcdf\ncmpi_mget_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L89216)
- [`document\netcdf\ncmpi_mget_var_short`](../../docs/core_catalog/bindings/document.lm2#L89221)
- [`document\netcdf\ncmpi_mget_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L89226)
- [`document\netcdf\ncmpi_mget_var_text`](../../docs/core_catalog/bindings/document.lm2#L89231)
- [`document\netcdf\ncmpi_mget_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L89236)
- [`document\netcdf\ncmpi_mget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L89241)
- [`document\netcdf\ncmpi_mget_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L89246)
- [`document\netcdf\ncmpi_mget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L89251)
- [`document\netcdf\ncmpi_mget_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L89256)
- [`document\netcdf\ncmpi_mget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89261)
- [`document\netcdf\ncmpi_mget_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L89266)
- [`document\netcdf\ncmpi_mget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L89271)
- [`document\netcdf\ncmpi_mget_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L89276)
- [`document\netcdf\ncmpi_mget_vara`](../../docs/core_catalog/bindings/document.lm2#L88229)
- [`document\netcdf\ncmpi_mget_vara_all`](../../docs/core_catalog/bindings/document.lm2#L88234)
- [`document\netcdf\ncmpi_mget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L88250)
- [`document\netcdf\ncmpi_mget_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L88255)
- [`document\netcdf\ncmpi_mget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L88260)
- [`document\netcdf\ncmpi_mget_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L88265)
- [`document\netcdf\ncmpi_mget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L88270)
- [`document\netcdf\ncmpi_mget_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L88275)
- [`document\netcdf\ncmpi_mget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L88280)
- [`document\netcdf\ncmpi_mget_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L88285)
- [`document\netcdf\ncmpi_mget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L88290)
- [`document\netcdf\ncmpi_mget_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88295)
- [`document\netcdf\ncmpi_mget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L88300)
- [`document\netcdf\ncmpi_mget_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88305)
- [`document\netcdf\ncmpi_mget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L88310)
- [`document\netcdf\ncmpi_mget_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L88315)
- [`document\netcdf\ncmpi_mget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L88320)
- [`document\netcdf\ncmpi_mget_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L88325)
- [`document\netcdf\ncmpi_mget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L88330)
- [`document\netcdf\ncmpi_mget_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88335)
- [`document\netcdf\ncmpi_mget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L88340)
- [`document\netcdf\ncmpi_mget_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88345)
- [`document\netcdf\ncmpi_mget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88350)
- [`document\netcdf\ncmpi_mget_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88355)
- [`document\netcdf\ncmpi_mget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L88360)
- [`document\netcdf\ncmpi_mget_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88365)
- [`document\netcdf\ncmpi_mget_varm`](../../docs/core_catalog/bindings/document.lm2#L85257)
- [`document\netcdf\ncmpi_mget_varm_all`](../../docs/core_catalog/bindings/document.lm2#L85262)
- [`document\netcdf\ncmpi_mget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L89318)
- [`document\netcdf\ncmpi_mget_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L89323)
- [`document\netcdf\ncmpi_mget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L89328)
- [`document\netcdf\ncmpi_mget_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L89333)
- [`document\netcdf\ncmpi_mget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L89338)
- [`document\netcdf\ncmpi_mget_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L89343)
- [`document\netcdf\ncmpi_mget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L89348)
- [`document\netcdf\ncmpi_mget_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L89353)
- [`document\netcdf\ncmpi_mget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L89358)
- [`document\netcdf\ncmpi_mget_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89363)
- [`document\netcdf\ncmpi_mget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L89368)
- [`document\netcdf\ncmpi_mget_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L89373)
- [`document\netcdf\ncmpi_mget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L89378)
- [`document\netcdf\ncmpi_mget_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L89383)
- [`document\netcdf\ncmpi_mget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L89388)
- [`document\netcdf\ncmpi_mget_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L89393)
- [`document\netcdf\ncmpi_mget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L89398)
- [`document\netcdf\ncmpi_mget_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L89403)
- [`document\netcdf\ncmpi_mget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L89408)
- [`document\netcdf\ncmpi_mget_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L89413)
- [`document\netcdf\ncmpi_mget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89418)
- [`document\netcdf\ncmpi_mget_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L89423)
- [`document\netcdf\ncmpi_mget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L89428)
- [`document\netcdf\ncmpi_mget_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L89433)
- [`document\netcdf\ncmpi_mget_vars`](../../docs/core_catalog/bindings/document.lm2#L86574)
- [`document\netcdf\ncmpi_mget_vars_all`](../../docs/core_catalog/bindings/document.lm2#L86579)
- [`document\netcdf\ncmpi_mget_vars_double`](../../docs/core_catalog/bindings/document.lm2#L86639)
- [`document\netcdf\ncmpi_mget_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L86644)
- [`document\netcdf\ncmpi_mget_vars_float`](../../docs/core_catalog/bindings/document.lm2#L86649)
- [`document\netcdf\ncmpi_mget_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L86654)
- [`document\netcdf\ncmpi_mget_vars_int`](../../docs/core_catalog/bindings/document.lm2#L86659)
- [`document\netcdf\ncmpi_mget_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L86664)
- [`document\netcdf\ncmpi_mget_vars_long`](../../docs/core_catalog/bindings/document.lm2#L86669)
- [`document\netcdf\ncmpi_mget_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L86674)
- [`document\netcdf\ncmpi_mget_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L86679)
- [`document\netcdf\ncmpi_mget_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L86684)
- [`document\netcdf\ncmpi_mget_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L86689)
- [`document\netcdf\ncmpi_mget_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L86694)
- [`document\netcdf\ncmpi_mget_vars_short`](../../docs/core_catalog/bindings/document.lm2#L86699)
- [`document\netcdf\ncmpi_mget_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L86704)
- [`document\netcdf\ncmpi_mget_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86709)
- [`document\netcdf\ncmpi_mget_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L86714)
- [`document\netcdf\ncmpi_mget_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L86719)
- [`document\netcdf\ncmpi_mget_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L86724)
- [`document\netcdf\ncmpi_mget_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L86729)
- [`document\netcdf\ncmpi_mget_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L86734)
- [`document\netcdf\ncmpi_mget_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86739)
- [`document\netcdf\ncmpi_mget_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86744)
- [`document\netcdf\ncmpi_mget_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L86749)
- [`document\netcdf\ncmpi_mget_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L86754)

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

- [`document\netcdf\ncmpi_iget_vars`](../../docs/core_catalog/bindings/document.lm2#L85302)
- [`document\netcdf\ncmpi_iget_vars_double`](../../docs/core_catalog/bindings/document.lm2#L88946)
- [`document\netcdf\ncmpi_iget_vars_float`](../../docs/core_catalog/bindings/document.lm2#L88951)
- [`document\netcdf\ncmpi_iget_vars_int`](../../docs/core_catalog/bindings/document.lm2#L88956)
- [`document\netcdf\ncmpi_iget_vars_long`](../../docs/core_catalog/bindings/document.lm2#L88961)
- [`document\netcdf\ncmpi_iget_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L88966)
- [`document\netcdf\ncmpi_iget_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L88971)
- [`document\netcdf\ncmpi_iget_vars_short`](../../docs/core_catalog/bindings/document.lm2#L88976)
- [`document\netcdf\ncmpi_iget_vars_text`](../../docs/core_catalog/bindings/document.lm2#L88981)
- [`document\netcdf\ncmpi_iget_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L88986)
- [`document\netcdf\ncmpi_iget_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L88991)
- [`document\netcdf\ncmpi_iget_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88996)
- [`document\netcdf\ncmpi_iget_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L89001)

### Variable-length data, caches and format interfaces

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `ip`, `datap` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `startp`, `countp`, `indexp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stridep`, `imapp` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |

- [`document\netcdf\ncrecget`](../../docs/core_catalog/bindings/document.lm2#L78990)
- [`document\netcdf\ncvarget`](../../docs/core_catalog/bindings/document.lm2#L77797)
- [`document\netcdf\ncvarget1`](../../docs/core_catalog/bindings/document.lm2#L78052)
- [`document\netcdf\ncvargetg`](../../docs/core_catalog/bindings/document.lm2#L78562)
- [`document\netcdf\ncvargets`](../../docs/core_catalog/bindings/document.lm2#L77527)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
