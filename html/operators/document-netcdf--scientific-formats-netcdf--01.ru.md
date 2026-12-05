# netCDF — netcdf.h: nc__create … nc_put_vara

[Все группы операторов](../operators.ru.md) · [netCDF](document-netcdf.ru.md)

Группа: `document\netcdf`.

<a id="library-scientific-formats-netcdf"></a>
## netCDF

Научные массивы используют целочисленные ID файлов, размерностей и именованных переменных. C-ошибки возвращаются знаковыми кодами состояния.

[Справка библиотеки](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) · [Каталог операций](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx)

### Пример

Поиск отсутствующего имени в корректном пустом наборе данных с проверкой NC_ENOTVAR.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_scientific_formats_netcdf\capi_f5aee3a7923cf9c6(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_ncid` | An open, fixture-owned NetCDF dataset containing no variables. |
| `arg_name` | A readable NUL-terminated string named missing\_variable. |
| `arg_varidp` | A writable native int output slot; do not consume its value when the status is NC\_ENOTVAR. |

Условия примера:

- Use a fresh diskless dataset where supported, or an isolated temporary dataset; verify creation before the lookup.
- Keep the dataset open through the request and close it with nc\_close after the test.

В проверке примера ожидается: `-49`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\netcdf\nc__create`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L649) | `EXTERNL int nc__create ( const char * path , int cmode , size_t initialsz , size_t * chunksizehintp , int * ncidp )` |
| [`document\netcdf\nc__create_mp`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1973) | `EXTERNL int nc__create_mp ( const char * path , int cmode , size_t initialsz , int basepe , size_t * chunksizehintp , int * ncidp )` |
| [`document\netcdf\nc__enddef`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1053) | `EXTERNL int nc__enddef ( int ncid , size_t h_minfree , size_t v_align , size_t v_minfree , size_t r_align )` |
| [`document\netcdf\nc__open`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L656) | `EXTERNL int nc__open ( const char * path , int mode , size_t * chunksizehintp , int * ncidp )` |
| [`document\netcdf\nc__open_mp`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1977) | `EXTERNL int nc__open_mp ( const char * path , int mode , int basepe , size_t * chunksizehintp , int * ncidp )` |
| [`document\netcdf\nc_abort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1063) | `EXTERNL int nc_abort ( int ncid )` |
| [`document\netcdf\nc_advise`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2032) | `EXTERNL void nc_advise ( const char * cdf_routine_name , int err , const char * fmt , ... )` |
| [`document\netcdf\nc_close`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1066) | `EXTERNL int nc_close ( int ncid )` |
| [`document\netcdf\nc_copy_att`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1135) | `EXTERNL int nc_copy_att ( int ncid_in , int varid_in , const char * name , int ncid_out , int varid_out )` |
| [`document\netcdf\nc_copy_data`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1896) | Copy vector of arbitrary type instances. `EXTERNL int nc_copy_data ( int ncid , nc_type xtypeid , const void * memory , size_t count , void * copy )` |
| [`document\netcdf\nc_copy_data_all`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1897) | `EXTERNL int nc_copy_data_all ( int ncid , nc_type xtypeid , const void * memory , size_t count , void * * copyp )` |
| [`document\netcdf\nc_copy_var`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1271) | `EXTERNL int nc_copy_var ( int ncid_in , int varid , int ncid_out )` |
| [`document\netcdf\nc_create`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L653) | `EXTERNL int nc_create ( const char * path , int cmode , int * ncidp )` |
| [`document\netcdf\nc_def_compound`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L732) | `EXTERNL int nc_def_compound ( int ncid , size_t size , const char * name , nc_type * typeidp )` |
| [`document\netcdf\nc_def_dim`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1098) | `EXTERNL int nc_def_dim ( int ncid , const char * name , size_t len , int * idp )` |
| [`document\netcdf\nc_def_enum`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L857) | `EXTERNL int nc_def_enum ( int ncid , nc_type base_typeid , const char * name , nc_type * typeidp )` |
| [`document\netcdf\nc_def_grp`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L722) | `EXTERNL int nc_def_grp ( int parent_ncid , const char * name , int * new_ncid )` |
| [`document\netcdf\nc_def_opaque`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L890) | `EXTERNL int nc_def_opaque ( int ncid , size_t size , const char * name , nc_type * xtypep )` |
| [`document\netcdf\nc_def_user_format`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L627) | `EXTERNL int nc_def_user_format ( int mode_flag , NC_Dispatch * dispatch_table , char * magic_number )` |
| [`document\netcdf\nc_def_var`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1242) | `EXTERNL int nc_def_var ( int ncid , const char * name , nc_type xtype , int ndims , const int * dimidsp , int * varidp )` |
| [`document\netcdf\nc_def_var_chunking`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L990) | `EXTERNL int nc_def_var_chunking ( int ncid , int varid , int storage , const size_t * chunksizesp )` |
| [`document\netcdf\nc_def_var_deflate`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L962) | `EXTERNL int nc_def_var_deflate ( int ncid , int varid , int shuffle , int deflate , int deflate_level )` |
| [`document\netcdf\nc_def_var_endian`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1007) | `EXTERNL int nc_def_var_endian ( int ncid , int varid , int endian )` |
| [`document\netcdf\nc_def_var_fill`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L999) | `EXTERNL int nc_def_var_fill ( int ncid , int varid , int no_fill , const void * fill_value )` |
| [`document\netcdf\nc_def_var_filter`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1015) | `EXTERNL int nc_def_var_filter ( int ncid , int varid , unsigned int id , size_t nparams , const unsigned int * parms )` |
| [`document\netcdf\nc_def_var_fletcher32`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L981) | `EXTERNL int nc_def_var_fletcher32 ( int ncid , int varid , int fletcher32 )` |
| [`document\netcdf\nc_def_var_quantize`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L953) | `EXTERNL int nc_def_var_quantize ( int ncid , int varid , int quantize_mode , int nsd )` |
| [`document\netcdf\nc_def_var_szip`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L971) | `EXTERNL int nc_def_var_szip ( int ncid , int varid , int options_mask , int pixels_per_block )` |
| [`document\netcdf\nc_def_vlen`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L822) | `EXTERNL int nc_def_vlen ( int ncid , const char * name , nc_type base_typeid , nc_type * xtypep )` |
| [`document\netcdf\nc_del_att`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1141) | `EXTERNL int nc_del_att ( int ncid , int varid , const char * name )` |
| [`document\netcdf\nc_delete`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1961) | `EXTERNL int nc_delete ( const char * path )` |
| [`document\netcdf\nc_delete_mp`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1981) | `EXTERNL int nc_delete_mp ( const char * path , int basepe )` |
| [`document\netcdf\nc_enddef`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1057) | `EXTERNL int nc_enddef ( int ncid )` |
| [`document\netcdf\nc_finalize`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2165) | `EXTERNL int nc_finalize ( void )` |
| [`document\netcdf\nc_free_string`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1840) | `EXTERNL int nc_free_string ( size_t nelems , char * * data )` |
| [`document\netcdf\nc_free_vlen`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1860) | `EXTERNL int nc_free_vlen ( nc_vlen_t * vl )` |
| [`document\netcdf\nc_free_vlens`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1856) | `EXTERNL int nc_free_vlens ( size_t nelems , nc_vlen_t vlens [ ] )` |
| [`document\netcdf\nc_get_alignment`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L638) | `EXTERNL int nc_get_alignment ( int * thresholdp , int * alignmentp )` |
| [`document\netcdf\nc_get_att`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L850) | `EXTERNL int nc_get_att ( int ncid , int varid , const char * name , void * ip )` |
| [`document\netcdf\nc_get_att_double`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1206) | `EXTERNL int nc_get_att_double ( int ncid , int varid , const char * name , double * ip )` |
| [`document\netcdf\nc_get_att_float`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1199) | `EXTERNL int nc_get_att_float ( int ncid , int varid , const char * name , float * ip )` |
| [`document\netcdf\nc_get_att_int`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1185) | `EXTERNL int nc_get_att_int ( int ncid , int varid , const char * name , int * ip )` |
| [`document\netcdf\nc_get_att_long`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1192) | `EXTERNL int nc_get_att_long ( int ncid , int varid , const char * name , long * ip )` |
| [`document\netcdf\nc_get_att_longlong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1227) | `EXTERNL int nc_get_att_longlong ( int ncid , int varid , const char * name , long long * ip )` |
| [`document\netcdf\nc_get_att_schar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1171) | `EXTERNL int nc_get_att_schar ( int ncid , int varid , const char * name , signed char * ip )` |
| [`document\netcdf\nc_get_att_short`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1178) | `EXTERNL int nc_get_att_short ( int ncid , int varid , const char * name , short * ip )` |
| [`document\netcdf\nc_get_att_string`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1157) | `EXTERNL int nc_get_att_string ( int ncid , int varid , const char * name , char * * ip )` |
| [`document\netcdf\nc_get_att_text`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1150) | `EXTERNL int nc_get_att_text ( int ncid , int varid , const char * name , char * ip )` |
| [`document\netcdf\nc_get_att_ubyte`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1906) | `EXTERNL int nc_get_att_ubyte ( int ncid , int varid , const char * name , unsigned char * ip )` |
| [`document\netcdf\nc_get_att_uchar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1164) | `EXTERNL int nc_get_att_uchar ( int ncid , int varid , const char * name , unsigned char * ip )` |
| [`document\netcdf\nc_get_att_uint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1220) | `EXTERNL int nc_get_att_uint ( int ncid , int varid , const char * name , unsigned int * ip )` |
| [`document\netcdf\nc_get_att_ulonglong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1234) | `EXTERNL int nc_get_att_ulonglong ( int ncid , int varid , const char * name , unsigned long long * ip )` |
| [`document\netcdf\nc_get_att_ushort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1213) | `EXTERNL int nc_get_att_ushort ( int ncid , int varid , const char * name , unsigned short * ip )` |
| [`document\netcdf\nc_get_chunk_cache`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1036) | `EXTERNL int nc_get_chunk_cache ( size_t * sizep , size_t * nelemsp , float * preemptionp )` |
| [`document\netcdf\nc_get_meta_block_size`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L646) | `EXTERNL int nc_get_meta_block_size ( size_t * sizep )` |
| [`document\netcdf\nc_get_var`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L902) | `EXTERNL int nc_get_var ( int ncid , int varid , void * ip )` |
| [`document\netcdf\nc_get_var1`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L911) | `EXTERNL int nc_get_var1 ( int ncid , int varid , const size_t * indexp , void * ip )` |
| [`document\netcdf\nc_get_var1_double`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1333) | `EXTERNL int nc_get_var1_double ( int ncid , int varid , const size_t * indexp , double * ip )` |
| [`document\netcdf\nc_get_var1_float`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1327) | `EXTERNL int nc_get_var1_float ( int ncid , int varid , const size_t * indexp , float * ip )` |
| [`document\netcdf\nc_get_var1_int`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1315) | `EXTERNL int nc_get_var1_int ( int ncid , int varid , const size_t * indexp , int * ip )` |
| [`document\netcdf\nc_get_var1_long`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1321) | `EXTERNL int nc_get_var1_long ( int ncid , int varid , const size_t * indexp , long * ip )` |
| [`document\netcdf\nc_get_var1_longlong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1356) | `EXTERNL int nc_get_var1_longlong ( int ncid , int varid , const size_t * indexp , long long * ip )` |
| [`document\netcdf\nc_get_var1_schar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1300) | `EXTERNL int nc_get_var1_schar ( int ncid , int varid , const size_t * indexp , signed char * ip )` |
| [`document\netcdf\nc_get_var1_short`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1308) | `EXTERNL int nc_get_var1_short ( int ncid , int varid , const size_t * indexp , short * ip )` |
| [`document\netcdf\nc_get_var1_string`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1372) | `EXTERNL int nc_get_var1_string ( int ncid , int varid , const size_t * indexp , char * * ip )` |
| [`document\netcdf\nc_get_var1_text`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1285) | `EXTERNL int nc_get_var1_text ( int ncid , int varid , const size_t * indexp , char * ip )` |
| [`document\netcdf\nc_get_var1_ubyte`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1912) | `EXTERNL int nc_get_var1_ubyte ( int ncid , int varid , const size_t * indexp , unsigned char * ip )` |
| [`document\netcdf\nc_get_var1_uchar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1292) | `EXTERNL int nc_get_var1_uchar ( int ncid , int varid , const size_t * indexp , unsigned char * ip )` |
| [`document\netcdf\nc_get_var1_uint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1348) | `EXTERNL int nc_get_var1_uint ( int ncid , int varid , const size_t * indexp , unsigned int * ip )` |
| [`document\netcdf\nc_get_var1_ulonglong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1364) | `EXTERNL int nc_get_var1_ulonglong ( int ncid , int varid , const size_t * indexp , unsigned long long * ip )` |
| [`document\netcdf\nc_get_var1_ushort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1340) | `EXTERNL int nc_get_var1_ushort ( int ncid , int varid , const size_t * indexp , unsigned short * ip )` |
| [`document\netcdf\nc_get_var_chunk_cache`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1045) | `EXTERNL int nc_get_var_chunk_cache ( int ncid , int varid , size_t * sizep , size_t * nelemsp , float * preemptionp )` |
| [`document\netcdf\nc_get_var_double`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1797) | `EXTERNL int nc_get_var_double ( int ncid , int varid , double * ip )` |
| [`document\netcdf\nc_get_var_float`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1791) | `EXTERNL int nc_get_var_float ( int ncid , int varid , float * ip )` |
| [`document\netcdf\nc_get_var_int`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1779) | `EXTERNL int nc_get_var_int ( int ncid , int varid , int * ip )` |
| [`document\netcdf\nc_get_var_long`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1785) | `EXTERNL int nc_get_var_long ( int ncid , int varid , long * ip )` |
| [`document\netcdf\nc_get_var_longlong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1815) | `EXTERNL int nc_get_var_longlong ( int ncid , int varid , long long * ip )` |
| [`document\netcdf\nc_get_var_schar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1767) | `EXTERNL int nc_get_var_schar ( int ncid , int varid , signed char * ip )` |
| [`document\netcdf\nc_get_var_short`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1773) | `EXTERNL int nc_get_var_short ( int ncid , int varid , short * ip )` |
| [`document\netcdf\nc_get_var_string`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1827) | `EXTERNL int nc_get_var_string ( int ncid , int varid , char * * ip )` |
| [`document\netcdf\nc_get_var_text`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1755) | `EXTERNL int nc_get_var_text ( int ncid , int varid , char * ip )` |
| [`document\netcdf\nc_get_var_ubyte`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1940) | `EXTERNL int nc_get_var_ubyte ( int ncid , int varid , unsigned char * ip )` |
| [`document\netcdf\nc_get_var_uchar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1761) | `EXTERNL int nc_get_var_uchar ( int ncid , int varid , unsigned char * ip )` |
| [`document\netcdf\nc_get_var_uint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1809) | `EXTERNL int nc_get_var_uint ( int ncid , int varid , unsigned int * ip )` |
| [`document\netcdf\nc_get_var_ulonglong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1821) | `EXTERNL int nc_get_var_ulonglong ( int ncid , int varid , unsigned long long * ip )` |
| [`document\netcdf\nc_get_var_ushort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1803) | `EXTERNL int nc_get_var_ushort ( int ncid , int varid , unsigned short * ip )` |
| [`document\netcdf\nc_get_vara`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L920) | `EXTERNL int nc_get_vara ( int ncid , int varid , const size_t * startp , const size_t * countp , void * ip )` |
| [`document\netcdf\nc_get_vara_double`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1439) | `EXTERNL int nc_get_vara_double ( int ncid , int varid , const size_t * startp , const size_t * countp , double * ip )` |
| [`document\netcdf\nc_get_vara_float`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1431) | `EXTERNL int nc_get_vara_float ( int ncid , int varid , const size_t * startp , const size_t * countp , float * ip )` |
| [`document\netcdf\nc_get_vara_int`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1415) | `EXTERNL int nc_get_vara_int ( int ncid , int varid , const size_t * startp , const size_t * countp , int * ip )` |
| [`document\netcdf\nc_get_vara_long`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1423) | `EXTERNL int nc_get_vara_long ( int ncid , int varid , const size_t * startp , const size_t * countp , long * ip )` |
| [`document\netcdf\nc_get_vara_longlong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1463) | `EXTERNL int nc_get_vara_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , long long * ip )` |
| [`document\netcdf\nc_get_vara_schar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1399) | `EXTERNL int nc_get_vara_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , signed char * ip )` |
| [`document\netcdf\nc_get_vara_short`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1407) | `EXTERNL int nc_get_vara_short ( int ncid , int varid , const size_t * startp , const size_t * countp , short * ip )` |
| [`document\netcdf\nc_get_vara_string`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1479) | `EXTERNL int nc_get_vara_string ( int ncid , int varid , const size_t * startp , const size_t * countp , char * * ip )` |
| [`document\netcdf\nc_get_vara_text`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1383) | `EXTERNL int nc_get_vara_text ( int ncid , int varid , const size_t * startp , const size_t * countp , char * ip )` |
| [`document\netcdf\nc_get_vara_ubyte`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1918) | `EXTERNL int nc_get_vara_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned char * ip )` |
| [`document\netcdf\nc_get_vara_uchar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1391) | `EXTERNL int nc_get_vara_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned char * ip )` |
| [`document\netcdf\nc_get_vara_uint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1455) | `EXTERNL int nc_get_vara_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned int * ip )` |
| [`document\netcdf\nc_get_vara_ulonglong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1471) | `EXTERNL int nc_get_vara_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned long long * ip )` |
| [`document\netcdf\nc_get_vara_ushort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1447) | `EXTERNL int nc_get_vara_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned short * ip )` |
| [`document\netcdf\nc_get_varm`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L943) | `EXTERNL int nc_get_varm ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , void * ip )` |
| [`document\netcdf\nc_get_varm_double`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1694) | `EXTERNL int nc_get_varm_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , double * ip )` |
| [`document\netcdf\nc_get_varm_float`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1684) | `EXTERNL int nc_get_varm_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , float * ip )` |
| [`document\netcdf\nc_get_varm_int`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1664) | `EXTERNL int nc_get_varm_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , int * ip )` |
| [`document\netcdf\nc_get_varm_long`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1674) | `EXTERNL int nc_get_varm_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , long * ip )` |
| [`document\netcdf\nc_get_varm_longlong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1724) | `EXTERNL int nc_get_varm_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , long long * ip )` |
| [`document\netcdf\nc_get_varm_schar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1644) | `EXTERNL int nc_get_varm_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , signed char * ip )` |
| [`document\netcdf\nc_get_varm_short`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1654) | `EXTERNL int nc_get_varm_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , short * ip )` |
| [`document\netcdf\nc_get_varm_string`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1744) | `EXTERNL int nc_get_varm_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , char * * ip )` |
| [`document\netcdf\nc_get_varm_text`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1624) | `EXTERNL int nc_get_varm_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , char * ip )` |
| [`document\netcdf\nc_get_varm_ubyte`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1933) | `EXTERNL int nc_get_varm_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned char * ip )` |
| [`document\netcdf\nc_get_varm_uchar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1634) | `EXTERNL int nc_get_varm_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned char * ip )` |
| [`document\netcdf\nc_get_varm_uint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1714) | `EXTERNL int nc_get_varm_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned int * ip )` |
| [`document\netcdf\nc_get_varm_ulonglong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1734) | `EXTERNL int nc_get_varm_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned long long * ip )` |
| [`document\netcdf\nc_get_varm_ushort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1704) | `EXTERNL int nc_get_varm_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned short * ip )` |
| [`document\netcdf\nc_get_vars`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L931) | `EXTERNL int nc_get_vars ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , void * ip )` |
| [`document\netcdf\nc_get_vars_double`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1561) | `EXTERNL int nc_get_vars_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , double * ip )` |
| [`document\netcdf\nc_get_vars_float`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1551) | `EXTERNL int nc_get_vars_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , float * ip )` |
| [`document\netcdf\nc_get_vars_int`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1531) | `EXTERNL int nc_get_vars_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , int * ip )` |
| [`document\netcdf\nc_get_vars_long`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1541) | `EXTERNL int nc_get_vars_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , long * ip )` |
| [`document\netcdf\nc_get_vars_longlong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1591) | `EXTERNL int nc_get_vars_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , long long * ip )` |
| [`document\netcdf\nc_get_vars_schar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1511) | `EXTERNL int nc_get_vars_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , signed char * ip )` |
| [`document\netcdf\nc_get_vars_short`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1521) | `EXTERNL int nc_get_vars_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , short * ip )` |
| [`document\netcdf\nc_get_vars_string`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1611) | `EXTERNL int nc_get_vars_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , char * * ip )` |
| [`document\netcdf\nc_get_vars_text`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1491) | `EXTERNL int nc_get_vars_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , char * ip )` |
| [`document\netcdf\nc_get_vars_ubyte`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1925) | `EXTERNL int nc_get_vars_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned char * ip )` |
| [`document\netcdf\nc_get_vars_uchar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1501) | `EXTERNL int nc_get_vars_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned char * ip )` |
| [`document\netcdf\nc_get_vars_uint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1581) | `EXTERNL int nc_get_vars_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned int * ip )` |
| [`document\netcdf\nc_get_vars_ulonglong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1601) | `EXTERNL int nc_get_vars_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned long long * ip )` |
| [`document\netcdf\nc_get_vars_ushort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1571) | `EXTERNL int nc_get_vars_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned short * ip )` |
| [`document\netcdf\nc_get_vlen_element`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L835) | `EXTERNL int nc_get_vlen_element ( int ncid , int typeid1 , const void * vlen_element , size_t * len , void * data )` |
| [`document\netcdf\nc_initialize`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2159) | `EXTERNL int nc_initialize ( void )` |
| [`document\netcdf\nc_inq`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1069) | `EXTERNL int nc_inq ( int ncid , int * ndimsp , int * nvarsp , int * nattsp , int * unlimdimidp )` |
| [`document\netcdf\nc_inq_att`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1119) | `EXTERNL int nc_inq_att ( int ncid , int varid , const char * name , nc_type * xtypep , size_t * lenp )` |
| [`document\netcdf\nc_inq_attid`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1123) | `EXTERNL int nc_inq_attid ( int ncid , int varid , const char * name , int * idp )` |
| [`document\netcdf\nc_inq_attlen`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1129) | `EXTERNL int nc_inq_attlen ( int ncid , int varid , const char * name , size_t * lenp )` |
| [`document\netcdf\nc_inq_attname`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1132) | `EXTERNL int nc_inq_attname ( int ncid , int varid , int attnum , char * name )` |
| [`document\netcdf\nc_inq_atttype`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1126) | `EXTERNL int nc_inq_atttype ( int ncid , int varid , const char * name , nc_type * xtypep )` |
| [`document\netcdf\nc_inq_base_pe`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1987) | `EXTERNL int nc_inq_base_pe ( int ncid , int * pe )` |
| [`document\netcdf\nc_inq_compound`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L755) | `EXTERNL int nc_inq_compound ( int ncid , nc_type xtype , char * name , size_t * sizep , size_t * nfieldsp )` |
| [`document\netcdf\nc_inq_compound_field`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L772) | `EXTERNL int nc_inq_compound_field ( int ncid , nc_type xtype , int fieldid , char * name , size_t * offsetp , nc_type * field_typeidp , int * ndimsp , int * dim_sizesp )` |
| [`document\netcdf\nc_inq_compound_fielddim_sizes`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L805) | `EXTERNL int nc_inq_compound_fielddim_sizes ( int ncid , nc_type xtype , int fieldid , int * dim_sizes )` |
| [`document\netcdf\nc_inq_compound_fieldindex`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L783) | `EXTERNL int nc_inq_compound_fieldindex ( int ncid , nc_type xtype , const char * name , int * fieldidp )` |
| [`document\netcdf\nc_inq_compound_fieldname`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L778) | `EXTERNL int nc_inq_compound_fieldname ( int ncid , nc_type xtype , int fieldid , char * name )` |
| [`document\netcdf\nc_inq_compound_fieldndims`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L799) | `EXTERNL int nc_inq_compound_fieldndims ( int ncid , nc_type xtype , int fieldid , int * ndimsp )` |
| [`document\netcdf\nc_inq_compound_fieldoffset`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L788) | `EXTERNL int nc_inq_compound_fieldoffset ( int ncid , nc_type xtype , int fieldid , size_t * offsetp )` |
| [`document\netcdf\nc_inq_compound_fieldtype`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L793) | `EXTERNL int nc_inq_compound_fieldtype ( int ncid , nc_type xtype , int fieldid , nc_type * field_typeidp )` |
| [`document\netcdf\nc_inq_compound_name`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L760) | `EXTERNL int nc_inq_compound_name ( int ncid , nc_type xtype , char * name )` |
| [`document\netcdf\nc_inq_compound_nfields`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L768) | `EXTERNL int nc_inq_compound_nfields ( int ncid , nc_type xtype , size_t * nfieldsp )` |
| [`document\netcdf\nc_inq_compound_size`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L764) | `EXTERNL int nc_inq_compound_size ( int ncid , nc_type xtype , size_t * sizep )` |
| [`document\netcdf\nc_inq_dim`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1104) | `EXTERNL int nc_inq_dim ( int ncid , int dimid , char * name , size_t * lenp )` |
| [`document\netcdf\nc_inq_dimid`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1101) | `EXTERNL int nc_inq_dimid ( int ncid , const char * name , int * idp )` |
| [`document\netcdf\nc_inq_dimids`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L708) | `EXTERNL int nc_inq_dimids ( int ncid , int * ndims , int * dimids , int include_parents )` |
| [`document\netcdf\nc_inq_dimlen`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1110) | `EXTERNL int nc_inq_dimlen ( int ncid , int dimid , size_t * lenp )` |
| [`document\netcdf\nc_inq_dimname`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1107) | `EXTERNL int nc_inq_dimname ( int ncid , int dimid , char * name )` |
| [`document\netcdf\nc_inq_enum`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L869) | `EXTERNL int nc_inq_enum ( int ncid , nc_type xtype , char * name , nc_type * base_nc_typep , size_t * base_sizep , size_t * num_membersp )` |
| [`document\netcdf\nc_inq_enum_ident`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L884) | `EXTERNL int nc_inq_enum_ident ( int ncid , nc_type xtype , long long value , char * identifier )` |
| [`document\netcdf\nc_inq_enum_member`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L875) | `EXTERNL int nc_inq_enum_member ( int ncid , nc_type xtype , int idx , char * name , void * value )` |
| [`document\netcdf\nc_inq_format`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1089) | `EXTERNL int nc_inq_format ( int ncid , int * formatp )` |
| [`document\netcdf\nc_inq_format_extended`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1093) | `EXTERNL int nc_inq_format_extended ( int ncid , int * formatp , int * modep )` |
| [`document\netcdf\nc_inq_grp_full_ncid`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L699) | `EXTERNL int nc_inq_grp_full_ncid ( int ncid , const char * full_name , int * grp_ncid )` |
| [`document\netcdf\nc_inq_grp_ncid`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L695) | `EXTERNL int nc_inq_grp_ncid ( int ncid , const char * grp_name , int * grp_ncid )` |
| [`document\netcdf\nc_inq_grp_parent`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L691) | `EXTERNL int nc_inq_grp_parent ( int ncid , int * parent_ncid )` |
| [`document\netcdf\nc_inq_grpname`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L678) | `EXTERNL int nc_inq_grpname ( int ncid , char * name )` |
| [`document\netcdf\nc_inq_grpname_full`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L683) | `EXTERNL int nc_inq_grpname_full ( int ncid , size_t * lenp , char * full_name )` |
| [`document\netcdf\nc_inq_grpname_len`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L687) | `EXTERNL int nc_inq_grpname_len ( int ncid , size_t * lenp )` |
| [`document\netcdf\nc_inq_grps`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L674) | `EXTERNL int nc_inq_grps ( int ncid , int * numgrps , int * ncids )` |
| [`document\netcdf\nc_inq_libvers`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L620) | `EXTERNL const char * nc_inq_libvers ( void )` |
| [`document\netcdf\nc_inq_natts`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1078) | `EXTERNL int nc_inq_natts ( int ncid , int * nattsp )` |
| [`document\netcdf\nc_inq_ncid`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L669) | `EXTERNL int nc_inq_ncid ( int ncid , const char * name , int * grp_ncid )` |
| [`document\netcdf\nc_inq_ndims`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1072) | `EXTERNL int nc_inq_ndims ( int ncid , int * ndimsp )` |
| [`document\netcdf\nc_inq_nvars`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1075) | `EXTERNL int nc_inq_nvars ( int ncid , int * nvarsp )` |
| [`document\netcdf\nc_inq_opaque`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L894) | `EXTERNL int nc_inq_opaque ( int ncid , nc_type xtype , char * name , size_t * sizep )` |
| [`document\netcdf\nc_inq_path`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L664) | `EXTERNL int nc_inq_path ( int ncid , size_t * pathlen , char * path )` |
| [`document\netcdf\nc_inq_type`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L747) | `EXTERNL int nc_inq_type ( int ncid , nc_type xtype , char * name , size_t * size )` |
| [`document\netcdf\nc_inq_type_equal`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L717) | `EXTERNL int nc_inq_type_equal ( int ncid1 , nc_type typeid1 , int ncid2 , nc_type typeid2 , int * equal )` |
| [`document\netcdf\nc_inq_typeid`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L751) | `EXTERNL int nc_inq_typeid ( int ncid , const char * name , nc_type * typeidp )` |
| [`document\netcdf\nc_inq_typeids`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L713) | `EXTERNL int nc_inq_typeids ( int ncid , int * ntypes , int * typeids )` |
| [`document\netcdf\nc_inq_unlimdim`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1081) | `EXTERNL int nc_inq_unlimdim ( int ncid , int * unlimdimidp )` |
| [`document\netcdf\nc_inq_unlimdims`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1085) | `EXTERNL int nc_inq_unlimdims ( int ncid , int * nunlimdimsp , int * unlimdimidsp )` |
| [`document\netcdf\nc_inq_user_format`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L630) | `EXTERNL int nc_inq_user_format ( int mode_flag , NC_Dispatch * * dispatch_table , char * magic_number )` |
| [`document\netcdf\nc_inq_user_type`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L840) | `EXTERNL int nc_inq_user_type ( int ncid , nc_type xtype , char * name , size_t * size , nc_type * base_nc_typep , size_t * nfieldsp , int * classp )` |
| [`document\netcdf\nc_inq_var`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1246) | `EXTERNL int nc_inq_var ( int ncid , int varid , char * name , nc_type * xtypep , int * ndimsp , int * dimidsp , int * nattsp )` |
| [`document\netcdf\nc_inq_var_chunking`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L994) | `EXTERNL int nc_inq_var_chunking ( int ncid , int varid , int * storagep , size_t * chunksizesp )` |
| [`document\netcdf\nc_inq_var_deflate`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L967) | `EXTERNL int nc_inq_var_deflate ( int ncid , int varid , int * shufflep , int * deflatep , int * deflate_levelp )` |
| [`document\netcdf\nc_inq_var_endian`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1011) | `EXTERNL int nc_inq_var_endian ( int ncid , int varid , int * endianp )` |
| [`document\netcdf\nc_inq_var_fill`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1003) | `EXTERNL int nc_inq_var_fill ( int ncid , int varid , int * no_fill , void * fill_valuep )` |
| [`document\netcdf\nc_inq_var_filter`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1019) | `EXTERNL int nc_inq_var_filter ( int ncid , int varid , unsigned int * idp , size_t * nparams , unsigned int * params )` |
| [`document\netcdf\nc_inq_var_fletcher32`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L985) | `EXTERNL int nc_inq_var_fletcher32 ( int ncid , int varid , int * fletcher32p )` |
| [`document\netcdf\nc_inq_var_quantize`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L957) | `EXTERNL int nc_inq_var_quantize ( int ncid , int varid , int * quantize_modep , int * nsdp )` |
| [`document\netcdf\nc_inq_var_szip`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L976) | `EXTERNL int nc_inq_var_szip ( int ncid , int varid , int * options_maskp , int * pixels_per_blockp )` |
| [`document\netcdf\nc_inq_vardimid`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1262) | `EXTERNL int nc_inq_vardimid ( int ncid , int varid , int * dimidsp )` |
| [`document\netcdf\nc_inq_varid`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1250) | `EXTERNL int nc_inq_varid ( int ncid , const char * name , int * varidp )` |
| [`document\netcdf\nc_inq_varids`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L703) | `EXTERNL int nc_inq_varids ( int ncid , int * nvars , int * varids )` |
| [`document\netcdf\nc_inq_varname`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1253) | `EXTERNL int nc_inq_varname ( int ncid , int varid , char * name )` |
| [`document\netcdf\nc_inq_varnatts`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1265) | `EXTERNL int nc_inq_varnatts ( int ncid , int varid , int * nattsp )` |
| [`document\netcdf\nc_inq_varndims`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1259) | `EXTERNL int nc_inq_varndims ( int ncid , int varid , int * ndimsp )` |
| [`document\netcdf\nc_inq_vartype`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1256) | `EXTERNL int nc_inq_vartype ( int ncid , int varid , nc_type * xtypep )` |
| [`document\netcdf\nc_inq_vlen`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L826) | `EXTERNL int nc_inq_vlen ( int ncid , nc_type xtype , char * name , size_t * datum_sizep , nc_type * base_nc_typep )` |
| [`document\netcdf\nc_insert_array_compound`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L741) | `EXTERNL int nc_insert_array_compound ( int ncid , nc_type xtype , const char * name , size_t offset , nc_type field_typeid , int ndims , const int * dim_sizes )` |
| [`document\netcdf\nc_insert_compound`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L736) | `EXTERNL int nc_insert_compound ( int ncid , nc_type xtype , const char * name , size_t offset , nc_type field_typeid )` |
| [`document\netcdf\nc_insert_enum`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L863) | `EXTERNL int nc_insert_enum ( int ncid , nc_type xtype , const char * name , const void * value )` |
| [`document\netcdf\nc_open`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L660) | `EXTERNL int nc_open ( const char * path , int mode , int * ncidp )` |
| [`document\netcdf\nc_put_att`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L845) | `EXTERNL int nc_put_att ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const void * op )` |
| [`document\netcdf\nc_put_att_double`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1202) | `EXTERNL int nc_put_att_double ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const double * op )` |
| [`document\netcdf\nc_put_att_float`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1195) | `EXTERNL int nc_put_att_float ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const float * op )` |
| [`document\netcdf\nc_put_att_int`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1181) | `EXTERNL int nc_put_att_int ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const int * op )` |
| [`document\netcdf\nc_put_att_long`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1188) | `EXTERNL int nc_put_att_long ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const long * op )` |
| [`document\netcdf\nc_put_att_longlong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1223) | `EXTERNL int nc_put_att_longlong ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const long long * op )` |
| [`document\netcdf\nc_put_att_schar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1167) | `EXTERNL int nc_put_att_schar ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const signed char * op )` |
| [`document\netcdf\nc_put_att_short`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1174) | `EXTERNL int nc_put_att_short ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const short * op )` |
| [`document\netcdf\nc_put_att_string`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1153) | `EXTERNL int nc_put_att_string ( int ncid , int varid , const char * name , size_t len , const char * * op )` |
| [`document\netcdf\nc_put_att_text`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1146) | `EXTERNL int nc_put_att_text ( int ncid , int varid , const char * name , size_t len , const char * op )` |
| [`document\netcdf\nc_put_att_ubyte`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1903) | `EXTERNL int nc_put_att_ubyte ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned char * op )` |
| [`document\netcdf\nc_put_att_uchar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1160) | `EXTERNL int nc_put_att_uchar ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned char * op )` |
| [`document\netcdf\nc_put_att_uint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1216) | `EXTERNL int nc_put_att_uint ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned int * op )` |
| [`document\netcdf\nc_put_att_ulonglong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1230) | `EXTERNL int nc_put_att_ulonglong ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned long long * op )` |
| [`document\netcdf\nc_put_att_ushort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1209) | `EXTERNL int nc_put_att_ushort ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned short * op )` |
| [`document\netcdf\nc_put_var`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L898) | `EXTERNL int nc_put_var ( int ncid , int varid , const void * op )` |
| [`document\netcdf\nc_put_var1`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L906) | `EXTERNL int nc_put_var1 ( int ncid , int varid , const size_t * indexp , const void * op )` |
| [`document\netcdf\nc_put_var1_double`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1330) | `EXTERNL int nc_put_var1_double ( int ncid , int varid , const size_t * indexp , const double * op )` |
| [`document\netcdf\nc_put_var1_float`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1324) | `EXTERNL int nc_put_var1_float ( int ncid , int varid , const size_t * indexp , const float * op )` |
| [`document\netcdf\nc_put_var1_int`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1312) | `EXTERNL int nc_put_var1_int ( int ncid , int varid , const size_t * indexp , const int * op )` |
| [`document\netcdf\nc_put_var1_long`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1318) | `EXTERNL int nc_put_var1_long ( int ncid , int varid , const size_t * indexp , const long * op )` |
| [`document\netcdf\nc_put_var1_longlong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1352) | `EXTERNL int nc_put_var1_longlong ( int ncid , int varid , const size_t * indexp , const long long * op )` |
| [`document\netcdf\nc_put_var1_schar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1296) | `EXTERNL int nc_put_var1_schar ( int ncid , int varid , const size_t * indexp , const signed char * op )` |
| [`document\netcdf\nc_put_var1_short`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1304) | `EXTERNL int nc_put_var1_short ( int ncid , int varid , const size_t * indexp , const short * op )` |
| [`document\netcdf\nc_put_var1_string`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1368) | `EXTERNL int nc_put_var1_string ( int ncid , int varid , const size_t * indexp , const char * * op )` |
| [`document\netcdf\nc_put_var1_text`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1282) | `EXTERNL int nc_put_var1_text ( int ncid , int varid , const size_t * indexp , const char * op )` |
| [`document\netcdf\nc_put_var1_ubyte`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1909) | `EXTERNL int nc_put_var1_ubyte ( int ncid , int varid , const size_t * indexp , const unsigned char * op )` |
| [`document\netcdf\nc_put_var1_uchar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1288) | `EXTERNL int nc_put_var1_uchar ( int ncid , int varid , const size_t * indexp , const unsigned char * op )` |
| [`document\netcdf\nc_put_var1_uint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1344) | `EXTERNL int nc_put_var1_uint ( int ncid , int varid , const size_t * indexp , const unsigned int * op )` |
| [`document\netcdf\nc_put_var1_ulonglong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1360) | `EXTERNL int nc_put_var1_ulonglong ( int ncid , int varid , const size_t * indexp , const unsigned long long * op )` |
| [`document\netcdf\nc_put_var1_ushort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1336) | `EXTERNL int nc_put_var1_ushort ( int ncid , int varid , const size_t * indexp , const unsigned short * op )` |
| [`document\netcdf\nc_put_var_double`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1794) | `EXTERNL int nc_put_var_double ( int ncid , int varid , const double * op )` |
| [`document\netcdf\nc_put_var_float`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1788) | `EXTERNL int nc_put_var_float ( int ncid , int varid , const float * op )` |
| [`document\netcdf\nc_put_var_int`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1776) | `EXTERNL int nc_put_var_int ( int ncid , int varid , const int * op )` |
| [`document\netcdf\nc_put_var_long`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1782) | `EXTERNL int nc_put_var_long ( int ncid , int varid , const long * op )` |
| [`document\netcdf\nc_put_var_longlong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1812) | `EXTERNL int nc_put_var_longlong ( int ncid , int varid , const long long * op )` |
| [`document\netcdf\nc_put_var_schar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1764) | `EXTERNL int nc_put_var_schar ( int ncid , int varid , const signed char * op )` |
| [`document\netcdf\nc_put_var_short`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1770) | `EXTERNL int nc_put_var_short ( int ncid , int varid , const short * op )` |
| [`document\netcdf\nc_put_var_string`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1824) | `EXTERNL int nc_put_var_string ( int ncid , int varid , const char * * op )` |
| [`document\netcdf\nc_put_var_text`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1752) | `EXTERNL int nc_put_var_text ( int ncid , int varid , const char * op )` |
| [`document\netcdf\nc_put_var_ubyte`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1937) | `EXTERNL int nc_put_var_ubyte ( int ncid , int varid , const unsigned char * op )` |
| [`document\netcdf\nc_put_var_uchar`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1758) | `EXTERNL int nc_put_var_uchar ( int ncid , int varid , const unsigned char * op )` |
| [`document\netcdf\nc_put_var_uint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1806) | `EXTERNL int nc_put_var_uint ( int ncid , int varid , const unsigned int * op )` |
| [`document\netcdf\nc_put_var_ulonglong`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1818) | `EXTERNL int nc_put_var_ulonglong ( int ncid , int varid , const unsigned long long * op )` |
| [`document\netcdf\nc_put_var_ushort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1800) | `EXTERNL int nc_put_var_ushort ( int ncid , int varid , const unsigned short * op )` |
| [`document\netcdf\nc_put_vara`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L915) | `EXTERNL int nc_put_vara ( int ncid , int varid , const size_t * startp , const size_t * countp , const void * op )` |

[Все группы операторов](../operators.ru.md) · [netCDF](document-netcdf.ru.md)
