# netCDF — netcdf.h: nc_put_vara_double … ncvarrename

[Все группы операторов](../operators.ru.md) · [netCDF](document-netcdf.ru.md)

Группа: `document\netcdf`.

<a id="library-scientific-formats-netcdf"></a>
## netCDF

Научные массивы используют целочисленные ID файлов, размерностей и именованных переменных. C-ошибки возвращаются знаковыми кодами состояния.

[Справка библиотеки](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) · [Каталог операций](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\netcdf\nc_put_vara_double`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1435) | `EXTERNL int nc_put_vara_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const double * op )` |
| [`document\netcdf\nc_put_vara_float`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1427) | `EXTERNL int nc_put_vara_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const float * op )` |
| [`document\netcdf\nc_put_vara_int`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1411) | `EXTERNL int nc_put_vara_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const int * op )` |
| [`document\netcdf\nc_put_vara_long`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1419) | `EXTERNL int nc_put_vara_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const long * op )` |
| [`document\netcdf\nc_put_vara_longlong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1459) | `EXTERNL int nc_put_vara_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const long long * op )` |
| [`document\netcdf\nc_put_vara_schar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1395) | `EXTERNL int nc_put_vara_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const signed char * op )` |
| [`document\netcdf\nc_put_vara_short`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1403) | `EXTERNL int nc_put_vara_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const short * op )` |
| [`document\netcdf\nc_put_vara_string`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1475) | `EXTERNL int nc_put_vara_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const char * * op )` |
| [`document\netcdf\nc_put_vara_text`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1379) | `EXTERNL int nc_put_vara_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const char * op )` |
| [`document\netcdf\nc_put_vara_ubyte`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1915) | `EXTERNL int nc_put_vara_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned char * op )` |
| [`document\netcdf\nc_put_vara_uchar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1387) | `EXTERNL int nc_put_vara_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned char * op )` |
| [`document\netcdf\nc_put_vara_uint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1451) | `EXTERNL int nc_put_vara_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned int * op )` |
| [`document\netcdf\nc_put_vara_ulonglong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1467) | `EXTERNL int nc_put_vara_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned long long * op )` |
| [`document\netcdf\nc_put_vara_ushort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1443) | `EXTERNL int nc_put_vara_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned short * op )` |
| [`document\netcdf\nc_put_varm`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L937) | `EXTERNL int nc_put_varm ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const void * op )` |
| [`document\netcdf\nc_put_varm_double`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1689) | `EXTERNL int nc_put_varm_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const double * op )` |
| [`document\netcdf\nc_put_varm_float`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1679) | `EXTERNL int nc_put_varm_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const float * op )` |
| [`document\netcdf\nc_put_varm_int`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1659) | `EXTERNL int nc_put_varm_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const int * op )` |
| [`document\netcdf\nc_put_varm_long`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1669) | `EXTERNL int nc_put_varm_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const long * op )` |
| [`document\netcdf\nc_put_varm_longlong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1719) | `EXTERNL int nc_put_varm_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const long long * op )` |
| [`document\netcdf\nc_put_varm_schar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1639) | `EXTERNL int nc_put_varm_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const signed char * op )` |
| [`document\netcdf\nc_put_varm_short`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1649) | `EXTERNL int nc_put_varm_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const short * op )` |
| [`document\netcdf\nc_put_varm_string`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1739) | `EXTERNL int nc_put_varm_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const char * * op )` |
| [`document\netcdf\nc_put_varm_text`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1619) | `EXTERNL int nc_put_varm_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const char * op )` |
| [`document\netcdf\nc_put_varm_ubyte`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1929) | `EXTERNL int nc_put_varm_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned char * op )` |
| [`document\netcdf\nc_put_varm_uchar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1629) | `EXTERNL int nc_put_varm_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned char * op )` |
| [`document\netcdf\nc_put_varm_uint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1709) | `EXTERNL int nc_put_varm_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned int * op )` |
| [`document\netcdf\nc_put_varm_ulonglong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1729) | `EXTERNL int nc_put_varm_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned long long * op )` |
| [`document\netcdf\nc_put_varm_ushort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1699) | `EXTERNL int nc_put_varm_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned short * op )` |
| [`document\netcdf\nc_put_vars`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L925) | `EXTERNL int nc_put_vars ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const void * op )` |
| [`document\netcdf\nc_put_vars_double`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1556) | `EXTERNL int nc_put_vars_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const double * op )` |
| [`document\netcdf\nc_put_vars_float`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1546) | `EXTERNL int nc_put_vars_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const float * op )` |
| [`document\netcdf\nc_put_vars_int`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1526) | `EXTERNL int nc_put_vars_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const int * op )` |
| [`document\netcdf\nc_put_vars_long`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1536) | `EXTERNL int nc_put_vars_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const long * op )` |
| [`document\netcdf\nc_put_vars_longlong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1586) | `EXTERNL int nc_put_vars_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const long long * op )` |
| [`document\netcdf\nc_put_vars_schar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1506) | `EXTERNL int nc_put_vars_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const signed char * op )` |
| [`document\netcdf\nc_put_vars_short`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1516) | `EXTERNL int nc_put_vars_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const short * op )` |
| [`document\netcdf\nc_put_vars_string`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1606) | `EXTERNL int nc_put_vars_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const char * * op )` |
| [`document\netcdf\nc_put_vars_text`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1486) | `EXTERNL int nc_put_vars_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const char * op )` |
| [`document\netcdf\nc_put_vars_ubyte`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1921) | `EXTERNL int nc_put_vars_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned char * op )` |
| [`document\netcdf\nc_put_vars_uchar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1496) | `EXTERNL int nc_put_vars_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned char * op )` |
| [`document\netcdf\nc_put_vars_uint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1576) | `EXTERNL int nc_put_vars_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned int * op )` |
| [`document\netcdf\nc_put_vars_ulonglong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1596) | `EXTERNL int nc_put_vars_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned long long * op )` |
| [`document\netcdf\nc_put_vars_ushort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1566) | `EXTERNL int nc_put_vars_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned short * op )` |
| [`document\netcdf\nc_put_vlen_element`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L831) | `EXTERNL int nc_put_vlen_element ( int ncid , int typeid1 , void * vlen_element , size_t len , const void * data )` |
| [`document\netcdf\nc_rc_get`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2170) | `EXTERNL char * nc_rc_get ( const char * key )` |
| [`document\netcdf\nc_rc_set`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2173) | `EXTERNL int nc_rc_set ( const char * key , const char * value )` |
| [`document\netcdf\nc_reclaim_data`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1880) | `EXTERNL int nc_reclaim_data ( int ncid , nc_type xtypeid , void * memory , size_t nelems )` |
| [`document\netcdf\nc_reclaim_data_all`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1881) | `EXTERNL int nc_reclaim_data_all ( int ncid , nc_type xtypeid , void * memory , size_t nelems )` |
| [`document\netcdf\nc_redef`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1049) | `EXTERNL int nc_redef ( int ncid )` |
| [`document\netcdf\nc_rename_att`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1138) | `EXTERNL int nc_rename_att ( int ncid , int varid , const char * name , const char * newname )` |
| [`document\netcdf\nc_rename_dim`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1113) | `EXTERNL int nc_rename_dim ( int ncid , int dimid , const char * name )` |
| [`document\netcdf\nc_rename_grp`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L726) | `EXTERNL int nc_rename_grp ( int grpid , const char * name )` |
| [`document\netcdf\nc_rename_var`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1268) | `EXTERNL int nc_rename_var ( int ncid , int varid , const char * name )` |
| [`document\netcdf\nc_set_alignment`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L634) | `EXTERNL int nc_set_alignment ( int threshold , int alignment )` |
| [`document\netcdf\nc_set_base_pe`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1984) | `EXTERNL int nc_set_base_pe ( int ncid , int pe )` |
| [`document\netcdf\nc_set_chunk_cache`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1032) | `EXTERNL int nc_set_chunk_cache ( size_t size , size_t nelems , float preemption )` |
| [`document\netcdf\nc_set_default_format`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1028) | `EXTERNL int nc_set_default_format ( int format , int * old_formatp )` |
| [`document\netcdf\nc_set_fill`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1023) | `EXTERNL int nc_set_fill ( int ncid , int fillmode , int * old_modep )` |
| [`document\netcdf\nc_set_log_level`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1947) | `EXTERNL int nc_set_log_level ( int new_level )` |
| [`document\netcdf\nc_set_meta_block_size`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L642) | `EXTERNL int nc_set_meta_block_size ( size_t size )` |
| [`document\netcdf\nc_set_var_chunk_cache`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1040) | `EXTERNL int nc_set_var_chunk_cache ( int ncid , int varid , size_t size , size_t nelems , float preemption )` |
| [`document\netcdf\nc_show_metadata`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1955) | `EXTERNL int nc_show_metadata ( int ncid )` |
| [`document\netcdf\nc_strerror`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L623) | `EXTERNL const char * nc_strerror ( int ncerr )` |
| [`document\netcdf\nc_sync`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1060) | `EXTERNL int nc_sync ( int ncid )` |
| [`document\netcdf\ncabort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2060) | `EXTERNL int ncabort ( int ncid )` |
| [`document\netcdf\ncattcopy`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2091) | `EXTERNL int ncattcopy ( int ncid_in , int varid_in , const char * name , int ncid_out , int varid_out )` |
| [`document\netcdf\ncattdel`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2101) | `EXTERNL int ncattdel ( int ncid , int varid , const char * name )` |
| [`document\netcdf\ncattget`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2088) | `EXTERNL int ncattget ( int ncid , int varid , const char * name , void * ip )` |
| [`document\netcdf\ncattinq`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2085) | `EXTERNL int ncattinq ( int ncid , int varid , const char * name , nc_type * xtypep , int * lenp )` |
| [`document\netcdf\ncattname`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2095) | `EXTERNL int ncattname ( int ncid , int varid , int attnum , char * name )` |
| [`document\netcdf\ncattput`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2081) | `EXTERNL int ncattput ( int ncid , int varid , const char * name , nc_type xtype , int len , const void * op )` |
| [`document\netcdf\ncattrename`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2098) | `EXTERNL int ncattrename ( int ncid , int varid , const char * name , const char * newname )` |
| [`document\netcdf\ncclose`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2063) | `EXTERNL int ncclose ( int ncid )` |
| [`document\netcdf\nccreate`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2042) | `EXTERNL int nccreate ( const char * path , int cmode )` |
| [`document\netcdf\ncdimdef`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2069) | `EXTERNL int ncdimdef ( int ncid , const char * name , long len )` |
| [`document\netcdf\ncdimid`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2072) | `EXTERNL int ncdimid ( int ncid , const char * name )` |
| [`document\netcdf\ncdiminq`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2075) | `EXTERNL int ncdiminq ( int ncid , int dimid , char * name , long * lenp )` |
| [`document\netcdf\ncdimrename`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2078) | `EXTERNL int ncdimrename ( int ncid , int dimid , const char * name )` |
| [`document\netcdf\ncendef`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2054) | `EXTERNL int ncendef ( int ncid )` |
| [`document\netcdf\ncinquire`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2066) | `EXTERNL int ncinquire ( int ncid , int * ndimsp , int * nvarsp , int * nattsp , int * unlimdimp )` |
| [`document\netcdf\ncopen`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2045) | `EXTERNL int ncopen ( const char * path , int mode )` |
| [`document\netcdf\ncrecget`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2151) | `EXTERNL int ncrecget ( int ncid , long recnum , void * * datap )` |
| [`document\netcdf\ncrecinq`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2148) | `EXTERNL int ncrecinq ( int ncid , int * nrecvarsp , int * recvaridsp , long * recsizesp )` |
| [`document\netcdf\ncrecput`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2154) | `EXTERNL int ncrecput ( int ncid , long recnum , void * const * datap )` |
| [`document\netcdf\ncredef`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2051) | `EXTERNL int ncredef ( int ncid )` |
| [`document\netcdf\ncsetfill`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2048) | `EXTERNL int ncsetfill ( int ncid , int fillmode )` |
| [`document\netcdf\ncsync`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2057) | `EXTERNL int ncsync ( int ncid )` |
| [`document\netcdf\nctypelen`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1991) | `EXTERNL int nctypelen ( nc_type datatype )` |
| [`document\netcdf\ncvardef`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2104) | `EXTERNL int ncvardef ( int ncid , const char * name , nc_type xtype , int ndims , const int * dimidsp )` |
| [`document\netcdf\ncvarget`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2125) | `EXTERNL int ncvarget ( int ncid , int varid , const long * startp , const long * countp , void * ip )` |
| [`document\netcdf\ncvarget1`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2118) | `EXTERNL int ncvarget1 ( int ncid , int varid , const long * indexp , void * ip )` |
| [`document\netcdf\ncvargetg`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2141) | `EXTERNL int ncvargetg ( int ncid , int varid , const long * startp , const long * countp , const long * stridep , const long * imapp , void * ip )` |
| [`document\netcdf\ncvargets`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2133) | `EXTERNL int ncvargets ( int ncid , int varid , const long * startp , const long * countp , const long * stridep , void * ip )` |
| [`document\netcdf\ncvarid`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2108) | `EXTERNL int ncvarid ( int ncid , const char * name )` |
| [`document\netcdf\ncvarinq`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2111) | `EXTERNL int ncvarinq ( int ncid , int varid , char * name , nc_type * xtypep , int * ndimsp , int * dimidsp , int * nattsp )` |
| [`document\netcdf\ncvarput`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2121) | `EXTERNL int ncvarput ( int ncid , int varid , const long * startp , const long * countp , const void * op )` |
| [`document\netcdf\ncvarput1`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2115) | `EXTERNL int ncvarput1 ( int ncid , int varid , const long * indexp , const void * op )` |
| [`document\netcdf\ncvarputg`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2137) | `EXTERNL int ncvarputg ( int ncid , int varid , const long * startp , const long * countp , const long * stridep , const long * imapp , const void * op )` |
| [`document\netcdf\ncvarputs`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2129) | `EXTERNL int ncvarputs ( int ncid , int varid , const long * startp , const long * countp , const long * stridep , const void * op )` |
| [`document\netcdf\ncvarrename`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2145) | `EXTERNL int ncvarrename ( int ncid , int varid , const char * name )` |

[Все группы операторов](../operators.ru.md) · [netCDF](document-netcdf.ru.md)
