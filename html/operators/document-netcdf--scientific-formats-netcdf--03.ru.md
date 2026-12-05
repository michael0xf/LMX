# netCDF — netcdf_aux.h … netcdf_vutils.h

[Все группы операторов](../operators.ru.md) · [netCDF](document-netcdf.ru.md)

Группа: `document\netcdf`.

<a id="library-scientific-formats-netcdf"></a>
## netCDF

Научные массивы используют целочисленные ID файлов, размерностей и именованных переменных. C-ошибки возвращаются знаковыми кодами состояния.

[Справка библиотеки](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) · [Каталог операций](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `netcdf_aux.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\netcdf\ncaux_abort_compound`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L95) | `EXTERNL int ncaux_abort_compound ( void * tag )` |
| [`document\netcdf\ncaux_add_field`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L96) | `EXTERNL int ncaux_add_field ( void * tag , const char * name , nc_type field_type , int ndims , const int * dimsizes )` |
| [`document\netcdf\ncaux_begin_compound`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L93) | `EXTERNL int ncaux_begin_compound ( int ncid , const char * name , int alignmode , void * * tag )` |
| [`document\netcdf\ncaux_class_alignment`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L85) | `EXTERNL int ncaux_class_alignment ( int ncclass , size_t * alignp )` |
| [`document\netcdf\ncaux_copy_data`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L51) | `EXTERNL int ncaux_copy_data ( int ncid , int xtype , void * memory , size_t count , void * copy )` |
| [`document\netcdf\ncaux_copy_data_all`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L52) | `EXTERNL int ncaux_copy_data_all ( int ncid , int xtype , void * memory , size_t count , void * * copyp )` |
| [`document\netcdf\ncaux_dump_data`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L54) | `EXTERNL int ncaux_dump_data ( int ncid , nc_type xtypeid , void * memory , size_t count , char * * buf )` |
| [`document\netcdf\ncaux_end_compound`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L94) | `EXTERNL int ncaux_end_compound ( void * tag , nc_type * xtypeid )` |
| [`document\netcdf\ncaux_h5filterspec_fix8`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L73) | `EXTERNL void ncaux_h5filterspec_fix8 ( unsigned char * mem , int decode )` |
| [`document\netcdf\ncaux_h5filterspec_free`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L72) | `EXTERNL void ncaux_h5filterspec_free ( struct NC_H5_Filterspec * f )` |
| [`document\netcdf\ncaux_h5filterspec_parse`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L69) | `EXTERNL int ncaux_h5filterspec_parse ( const char * txt , unsigned int * idp , size_t * nparamsp , unsigned int * * paramsp )` |
| [`document\netcdf\ncaux_h5filterspec_parse_parameter`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L71) | `EXTERNL int ncaux_h5filterspec_parse_parameter ( const char * txt , size_t * nuiparamsp , unsigned int * uiparams )` |
| [`document\netcdf\ncaux_h5filterspec_parselist`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L70) | `EXTERNL int ncaux_h5filterspec_parselist ( const char * txt0 , int * formatp , size_t * nspecsp , struct NC_H5_Filterspec * * * vectorp )` |
| [`document\netcdf\ncaux_inq_any_type`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L57) | `EXTERNL int ncaux_inq_any_type ( int ncid , nc_type typeid , char * name , size_t * size , nc_type * basetypep , size_t * nfieldsp , int * classp )` |
| [`document\netcdf\ncaux_parse_provenance`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L253) | Provide a parser for \_NCProperties attribute. `EXTERNL int ncaux_parse_provenance ( const char * ncprop , char * * * pairsp )` |
| [`document\netcdf\ncaux_plugin_path_append`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L195) | Modify a plugin path set to append a new directory to the end. `EXTERNL int ncaux_plugin_path_append ( struct NCPluginList * dirs , const char * dir )` |
| [`document\netcdf\ncaux_plugin_path_clear`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L174) | Clear the contents of a NCPluginList object. `EXTERNL int ncaux_plugin_path_clear ( struct NCPluginList * dirs )` |
| [`document\netcdf\ncaux_plugin_path_parse`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L138) | Parse a nul-terminated string into a sequence of path directories. `EXTERNL int ncaux_plugin_path_parse ( const char * pathlist , char sep , struct NCPluginList * dirs )` |
| [`document\netcdf\ncaux_plugin_path_parsen`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L127) | Parse a counted string into a sequence of path directories. `EXTERNL int ncaux_plugin_path_parsen ( size_t pathlen , const char * pathlist , char sep , struct NCPluginList * dirs )` |
| [`document\netcdf\ncaux_plugin_path_prepend`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L205) | Modify a plugin path set to prepend a new directory to the front. `EXTERNL int ncaux_plugin_path_prepend ( struct NCPluginList * dirs , const char * dir )` |
| [`document\netcdf\ncaux_plugin_path_reclaim`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L185) | `EXTERNL int ncaux_plugin_path_reclaim ( struct NCPluginList * dirs )` |
| [`document\netcdf\ncaux_plugin_path_stringget`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L233) | `EXTERNL int ncaux_plugin_path_stringget ( int pathlen , char * path )` |
| [`document\netcdf\ncaux_plugin_path_stringlen`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L221) | `EXTERNL int ncaux_plugin_path_stringlen ( void )` |
| [`document\netcdf\ncaux_plugin_path_stringset`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L246) | Set the current sequence of directories in the internal global plugin path list to the sequence of directories encoded as a string path using ';' as a path separator. `EXTERNL int ncaux_plugin_path_stringset ( int pathlen , const char * path )` |
| [`document\netcdf\ncaux_plugin_path_tostring`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L164) | Concatenate a vector of directories with the separator between. `EXTERNL int ncaux_plugin_path_tostring ( const struct NCPluginList * dirs , char sep , char * * catp )` |
| [`document\netcdf\ncaux_readfile`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L78) | `EXTERNL int ncaux_readfile ( const char * filename , size_t * sizep , void * * content )` |
| [`document\netcdf\ncaux_reclaim_data`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L49) | `EXTERNL int ncaux_reclaim_data ( int ncid , int xtype , void * memory , size_t count )` |
| [`document\netcdf\ncaux_reclaim_data_all`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L50) | `EXTERNL int ncaux_reclaim_data_all ( int ncid , int xtype , void * memory , size_t count )` |
| [`document\netcdf\ncaux_type_alignment`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L84) | `EXTERNL int ncaux_type_alignment ( int xtype , int ncid , size_t * alignp )` |
| [`document\netcdf\ncaux_writefile`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L79) | `EXTERNL int ncaux_writefile ( const char * filename , size_t size , void * content )` |

#### `netcdf_dispatch.h.in`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\netcdf\NC_NOOP_inq_filter_avail`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L194) | `EXTERNL int NC_NOOP_inq_filter_avail ( int ncid , unsigned id )` |
| [`document\netcdf\NC_NOOP_inq_var_filter_ids`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L192) | `EXTERNL int NC_NOOP_inq_var_filter_ids ( int ncid , int varid , size_t * nfilters , unsigned int * filterids )` |
| [`document\netcdf\NC_NOOP_inq_var_filter_info`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L193) | `EXTERNL int NC_NOOP_inq_var_filter_info ( int ncid , int varid , unsigned int id , size_t * nparams , unsigned int * params )` |
| [`document\netcdf\NC_NOTNC3_get_varm`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L243) | `EXTERNL int NC_NOTNC3_get_varm ( int ncid , int varid , const size_t * start , const size_t * edges , const ptrdiff_t * stride , const ptrdiff_t * imapp , void * value0 , nc_type memtype )` |
| [`document\netcdf\NC_NOTNC3_put_varm`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L246) | `EXTERNL int NC_NOTNC3_put_varm ( int ncid , int varid , const size_t * start , const size_t * edges , const ptrdiff_t * stride , const ptrdiff_t * imapp , const void * value0 , nc_type memtype )` |
| [`document\netcdf\NC_NOTNC4_def_compound`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L198) | `EXTERNL int NC_NOTNC4_def_compound ( int , size_t , const char * , nc_type * )` |
| [`document\netcdf\NC_NOTNC4_def_enum`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L209) | `EXTERNL int NC_NOTNC4_def_enum ( int , nc_type , const char * , nc_type * )` |
| [`document\netcdf\NC_NOTNC4_def_grp`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L196) | `EXTERNL int NC_NOTNC4_def_grp ( int , const char * , int * )` |
| [`document\netcdf\NC_NOTNC4_def_opaque`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L213) | `EXTERNL int NC_NOTNC4_def_opaque ( int , size_t , const char * , nc_type * )` |
| [`document\netcdf\NC_NOTNC4_def_var_chunking`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L216) | `EXTERNL int NC_NOTNC4_def_var_chunking ( int , int , int , const size_t * )` |
| [`document\netcdf\NC_NOTNC4_def_var_deflate`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L214) | `EXTERNL int NC_NOTNC4_def_var_deflate ( int , int , int , int , int )` |
| [`document\netcdf\NC_NOTNC4_def_var_endian`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L217) | `EXTERNL int NC_NOTNC4_def_var_endian ( int , int , int )` |
| [`document\netcdf\NC_NOTNC4_def_var_filter`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L188) | `EXTERNL int NC_NOTNC4_def_var_filter ( int , int , unsigned int , size_t , const unsigned int * )` |
| [`document\netcdf\NC_NOTNC4_def_var_fletcher32`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L215) | `EXTERNL int NC_NOTNC4_def_var_fletcher32 ( int , int , int )` |
| [`document\netcdf\NC_NOTNC4_def_var_quantize`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L232) | `EXTERNL int NC_NOTNC4_def_var_quantize ( int , int , int , int )` |
| [`document\netcdf\NC_NOTNC4_def_vlen`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L206) | `EXTERNL int NC_NOTNC4_def_vlen ( int , const char * , nc_type base_typeid , nc_type * )` |
| [`document\netcdf\NC_NOTNC4_get_var_chunk_cache`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L219) | `EXTERNL int NC_NOTNC4_get_var_chunk_cache ( int , int , size_t * , size_t * , float * )` |
| [`document\netcdf\NC_NOTNC4_get_vlen_element`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L208) | `EXTERNL int NC_NOTNC4_get_vlen_element ( int , int , const void * , size_t * , void * )` |
| [`document\netcdf\NC_NOTNC4_inq_compound_field`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L203) | `EXTERNL int NC_NOTNC4_inq_compound_field ( int , nc_type , int , char * , size_t * , nc_type * , int * , int * )` |
| [`document\netcdf\NC_NOTNC4_inq_compound_fieldindex`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L205) | `EXTERNL int NC_NOTNC4_inq_compound_fieldindex ( int , nc_type , const char * , int * )` |
| [`document\netcdf\NC_NOTNC4_inq_dimids`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L228) | `EXTERNL int NC_NOTNC4_inq_dimids ( int , int * , int * , int )` |
| [`document\netcdf\NC_NOTNC4_inq_enum_ident`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L212) | `EXTERNL int NC_NOTNC4_inq_enum_ident ( int , nc_type , long long , char * )` |
| [`document\netcdf\NC_NOTNC4_inq_enum_member`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L211) | `EXTERNL int NC_NOTNC4_inq_enum_member ( int , nc_type , int , char * , void * )` |
| [`document\netcdf\NC_NOTNC4_inq_grp_full_ncid`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L226) | `EXTERNL int NC_NOTNC4_inq_grp_full_ncid ( int , const char * , int * )` |
| [`document\netcdf\NC_NOTNC4_inq_grp_parent`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L225) | `EXTERNL int NC_NOTNC4_inq_grp_parent ( int , int * )` |
| [`document\netcdf\NC_NOTNC4_inq_grpname`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L223) | `EXTERNL int NC_NOTNC4_inq_grpname ( int , char * )` |
| [`document\netcdf\NC_NOTNC4_inq_grpname_full`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L224) | `EXTERNL int NC_NOTNC4_inq_grpname_full ( int , size_t * , char * )` |
| [`document\netcdf\NC_NOTNC4_inq_grps`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L222) | `EXTERNL int NC_NOTNC4_inq_grps ( int , int * , int * )` |
| [`document\netcdf\NC_NOTNC4_inq_ncid`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L221) | `EXTERNL int NC_NOTNC4_inq_ncid ( int , const char * , int * )` |
| [`document\netcdf\NC_NOTNC4_inq_typeid`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L202) | `EXTERNL int NC_NOTNC4_inq_typeid ( int , const char * , nc_type * )` |
| [`document\netcdf\NC_NOTNC4_inq_typeids`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L229) | `EXTERNL int NC_NOTNC4_inq_typeids ( int , int * , int * )` |
| [`document\netcdf\NC_NOTNC4_inq_user_type`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L230) | `EXTERNL int NC_NOTNC4_inq_user_type ( int , nc_type , char * , size_t * , nc_type * , size_t * , int * )` |
| [`document\netcdf\NC_NOTNC4_inq_var_filter_ids`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L190) | `EXTERNL int NC_NOTNC4_inq_var_filter_ids ( int ncid , int varid , size_t * nfilters , unsigned int * filterids )` |
| [`document\netcdf\NC_NOTNC4_inq_var_filter_info`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L191) | `EXTERNL int NC_NOTNC4_inq_var_filter_info ( int ncid , int varid , unsigned int id , size_t * nparams , unsigned int * params )` |
| [`document\netcdf\NC_NOTNC4_inq_var_quantize`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L233) | `EXTERNL int NC_NOTNC4_inq_var_quantize ( int , int , int * , int * )` |
| [`document\netcdf\NC_NOTNC4_inq_varids`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L227) | `EXTERNL int NC_NOTNC4_inq_varids ( int , int * , int * )` |
| [`document\netcdf\NC_NOTNC4_insert_array_compound`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L200) | `EXTERNL int NC_NOTNC4_insert_array_compound ( int , nc_type , const char * , size_t , nc_type , int , const int * )` |
| [`document\netcdf\NC_NOTNC4_insert_compound`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L199) | `EXTERNL int NC_NOTNC4_insert_compound ( int , nc_type , const char * , size_t , nc_type )` |
| [`document\netcdf\NC_NOTNC4_insert_enum`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L210) | `EXTERNL int NC_NOTNC4_insert_enum ( int , nc_type , const char * , const void * )` |
| [`document\netcdf\NC_NOTNC4_put_vlen_element`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L207) | `EXTERNL int NC_NOTNC4_put_vlen_element ( int , int , void * , size_t , const void * )` |
| [`document\netcdf\NC_NOTNC4_rename_grp`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L197) | `EXTERNL int NC_NOTNC4_rename_grp ( int , const char * )` |
| [`document\netcdf\NC_NOTNC4_set_var_chunk_cache`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L218) | `EXTERNL int NC_NOTNC4_set_var_chunk_cache ( int , int , size_t , size_t , float )` |
| [`document\netcdf\NC_NOTNC4_var_par_access`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L220) | `EXTERNL int NC_NOTNC4_var_par_access ( int , int , int )` |
| [`document\netcdf\NC_RO__enddef`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L167) | `EXTERNL int NC_RO__enddef ( int ncid , size_t h_minfree , size_t v_align , size_t v_minfree , size_t r_align )` |
| [`document\netcdf\NC_RO_create`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L163) | `EXTERNL int NC_RO_create ( const char * path , int cmode , size_t initialsz , int basepe , size_t * chunksizehintp , void * parameters , const NC_Dispatch * , int )` |
| [`document\netcdf\NC_RO_def_dim`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L182) | `EXTERNL int NC_RO_def_dim ( int ncid , const char * name , size_t len , int * idp )` |
| [`document\netcdf\NC_RO_def_var`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L176) | `EXTERNL int NC_RO_def_var ( int ncid , const char * name , nc_type xtype , int ndims , const int * dimidsp , int * varidp )` |
| [`document\netcdf\NC_RO_def_var_fill`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L170) | `EXTERNL int NC_RO_def_var_fill ( int , int , int , const void * )` |
| [`document\netcdf\NC_RO_del_att`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L173) | `EXTERNL int NC_RO_del_att ( int ncid , int varid , const char * )` |
| [`document\netcdf\NC_RO_put_att`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L174) | `EXTERNL int NC_RO_put_att ( int ncid , int varid , const char * name , nc_type datatype , size_t len , const void * value , nc_type )` |
| [`document\netcdf\NC_RO_put_vara`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L179) | `EXTERNL int NC_RO_put_vara ( int ncid , int varid , const size_t * start , const size_t * count , const void * value , nc_type )` |
| [`document\netcdf\NC_RO_redef`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L166) | `EXTERNL int NC_RO_redef ( int ncid )` |
| [`document\netcdf\NC_RO_rename_att`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L171) | `EXTERNL int NC_RO_rename_att ( int ncid , int varid , const char * name , const char * newname )` |
| [`document\netcdf\NC_RO_rename_dim`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L183) | `EXTERNL int NC_RO_rename_dim ( int ncid , int dimid , const char * name )` |
| [`document\netcdf\NC_RO_rename_var`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L178) | `EXTERNL int NC_RO_rename_var ( int ncid , int varid , const char * name )` |
| [`document\netcdf\NC_RO_set_fill`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L184) | `EXTERNL int NC_RO_set_fill ( int ncid , int fillmode , int * old_modep )` |
| [`document\netcdf\NC_RO_sync`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L169) | `EXTERNL int NC_RO_sync ( int ncid )` |

#### `netcdf_filter.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\netcdf\nc_def_var_blosc`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L110) | `EXTERNL int nc_def_var_blosc ( int ncid , int varid , unsigned subcompressor , unsigned level , unsigned blocksize , unsigned addshuffle )` |
| [`document\netcdf\nc_def_var_bzip2`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L103) | `EXTERNL int nc_def_var_bzip2 ( int ncid , int varid , int level )` |
| [`document\netcdf\nc_def_var_zstandard`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L107) | `EXTERNL int nc_def_var_zstandard ( int ncid , int varid , int level )` |
| [`document\netcdf\nc_filter_path_query`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L114) | `EXTERNL int nc_filter_path_query ( int id )` |
| [`document\netcdf\nc_inq_filter_avail`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L98) | `EXTERNL int nc_inq_filter_avail ( int ncid , unsigned id )` |
| [`document\netcdf\nc_inq_var_blosc`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L111) | `EXTERNL int nc_inq_var_blosc ( int ncid , int varid , int * hasfilterp , unsigned * subcompressorp , unsigned * levelp , unsigned * blocksizep , unsigned * addshufflep )` |
| [`document\netcdf\nc_inq_var_bzip2`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L104) | `EXTERNL int nc_inq_var_bzip2 ( int ncid , int varid , int * hasfilterp , int * levelp )` |
| [`document\netcdf\nc_inq_var_filter_ids`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L86) | `EXTERNL int nc_inq_var_filter_ids ( int ncid , int varid , size_t * nfilters , unsigned int * filterids )` |
| [`document\netcdf\nc_inq_var_filter_info`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L89) | `EXTERNL int nc_inq_var_filter_info ( int ncid , int varid , unsigned int id , size_t * nparams , unsigned int * params )` |
| [`document\netcdf\nc_inq_var_zstandard`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L108) | `EXTERNL int nc_inq_var_zstandard ( int ncid , int varid , int * hasfilterp , int * levelp )` |
| [`document\netcdf\nc_plugin_path_get`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L158) | `EXTERNL int nc_plugin_path_get ( NCPluginList * dirs )` |
| [`document\netcdf\nc_plugin_path_ndirs`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L142) | `EXTERNL int nc_plugin_path_ndirs ( size_t * ndirsp )` |
| [`document\netcdf\nc_plugin_path_set`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L171) | Empty the current internal path sequence and replace with the sequence of directories argument. `EXTERNL int nc_plugin_path_set ( NCPluginList * dirs )` |

#### `netcdf_mem.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\netcdf\nc_close_memio`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L44) | `EXTERNL int nc_close_memio ( int ncid , NC_memio * info )` |
| [`document\netcdf\nc_create_mem`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L36) | `EXTERNL int nc_create_mem ( const char * path , int mode , size_t initialsize , int * ncidp )` |
| [`document\netcdf\nc_open_mem`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L34) | `EXTERNL int nc_open_mem ( const char * path , int mode , size_t size , void * memory , int * ncidp )` |
| [`document\netcdf\nc_open_memio`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L41) | `EXTERNL int nc_open_memio ( const char * path , int mode , NC_memio * info , int * ncidp )` |

#### `netcdf_par.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\netcdf\nc_create_par`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L36) | `EXTERNL int nc_create_par ( const char * path , int cmode , MPI_Comm comm , MPI_Info info , int * ncidp )` |
| [`document\netcdf\nc_create_par_fortran`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L50) | `EXTERNL int nc_create_par_fortran ( const char * path , int cmode , int comm , int info , int * ncidp )` |
| [`document\netcdf\nc_open_par`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L41) | `EXTERNL int nc_open_par ( const char * path , int mode , MPI_Comm comm , MPI_Info info , int * ncidp )` |
| [`document\netcdf\nc_open_par_fortran`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L53) | `EXTERNL int nc_open_par_fortran ( const char * path , int mode , int comm , int info , int * ncidp )` |
| [`document\netcdf\nc_var_par_access`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L47) | `EXTERNL int nc_var_par_access ( int ncid , int varid , int par_access )` |

#### `netcdf_vutils.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\netcdf\util_initialize`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L34) | `static void util_initialize ( void )` |
| [`document\netcdf\vlistexpand`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L40) | `static void vlistexpand ( VList * l )` |
| [`document\netcdf\vlistfirst`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L43) | `static void * vlistfirst ( VList * l )` |
| [`document\netcdf\vlistfree`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L39) | `static void vlistfree ( VList * l )` |
| [`document\netcdf\vlistfreeall`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L46) | `static void vlistfreeall ( VList * l )` |
| [`document\netcdf\vlistget`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L41) | `static void * vlistget ( VList * l , size_t index )` |
| [`document\netcdf\vlistinsert`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L44) | `static void vlistinsert ( VList * l , size_t pos , void * elem )` |
| [`document\netcdf\vlistnew`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L38) | `static VList * vlistnew ( void )` |
| [`document\netcdf\vlistpush`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L42) | `static void vlistpush ( VList * l , void * elem )` |
| [`document\netcdf\vlistremove`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L45) | `static void * vlistremove ( VList * l , size_t pos )` |
| [`document\netcdf\vsappend`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L51) | `static void vsappend ( VString * vs , const char elem )` |
| [`document\netcdf\vsappendn`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L50) | `static void vsappendn ( VString * vs , const char * elem , size_t n )` |
| [`document\netcdf\vsclone`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L59) | `static VString * vsclone ( VString * vs )` |
| [`document\netcdf\vsexpand`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L49) | `static void vsexpand ( VString * vs )` |
| [`document\netcdf\vsextract`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L57) | `static char * vsextract ( VString * vs )` |
| [`document\netcdf\vsfree`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L48) | `static void vsfree ( VString * vs )` |
| [`document\netcdf\vsgetp`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L58) | `static char * vsgetp ( VString * vs , size_t index )` |
| [`document\netcdf\vsinsertn`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L52) | `static void vsinsertn ( VString * vs , size_t pos , const void * s , size_t slen )` |
| [`document\netcdf\vsnew`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L47) | `static VString * vsnew ( void )` |
| [`document\netcdf\vsremoven`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L53) | `static void vsremoven ( VString * vs , size_t pos , size_t elide )` |
| [`document\netcdf\vssetalloc`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L54) | `static void vssetalloc ( VString * vs , size_t newalloc )` |
| [`document\netcdf\vssetcontents`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L56) | `static void vssetcontents ( VString * vs , char * contents , size_t length )` |
| [`document\netcdf\vssetlength`](../../third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L55) | `static void vssetlength ( VString * vs , size_t newlen )` |

[Все группы операторов](../operators.ru.md) · [netCDF](document-netcdf.ru.md)
