# cmp

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Group: `document\binary`.

<a id="library-archives-cmp"></a>
## cmp

Read and write MessagePack through caller-supplied I/O callbacks. The context borrows those callbacks and their storage.

[Library help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/archives_cmp.lm3) · [Operation catalog](../../docs/core_catalog/catalog/archives_cmp.lmx)

### Example

Read the MessagePack specification version supported by this CMP snapshot.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_cmp\capi_08f8746b69de6589(request := activeRequest)
```

The example check expects: `5`.

[Example, result check and source references](../../docs/core_catalog/bindings/archives_cmp.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`document\binary\cmp_init`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L137) | `void cmp_init ( cmp_ctx_t * ctx , void * buf , cmp_reader read , cmp_skipper skip , cmp_writer write )` |
| [`document\binary\cmp_mp_version`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L145) | `uint32_t cmp_mp_version ( void )` |
| [`document\binary\cmp_object_as_array`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L546) | `bool cmp_object_as_array ( const cmp_object_t * obj , uint32_t * size )` |
| [`document\binary\cmp_object_as_bin`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L545) | `bool cmp_object_as_bin ( const cmp_object_t * obj , uint32_t * size )` |
| [`document\binary\cmp_object_as_bool`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L543) | `bool cmp_object_as_bool ( const cmp_object_t * obj , bool * b )` |
| [`document\binary\cmp_object_as_char`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L531) | `bool cmp_object_as_char ( const cmp_object_t * obj , int8_t * c )` |
| [`document\binary\cmp_object_as_double`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L542) | `bool cmp_object_as_double ( const cmp_object_t * obj , double * d )` |
| [`document\binary\cmp_object_as_ext`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L548) | `bool cmp_object_as_ext ( const cmp_object_t * obj , int8_t * type , uint32_t * size )` |
| [`document\binary\cmp_object_as_float`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L541) | `bool cmp_object_as_float ( const cmp_object_t * obj , float * f )` |
| [`document\binary\cmp_object_as_int`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L533) | `bool cmp_object_as_int ( const cmp_object_t * obj , int32_t * i )` |
| [`document\binary\cmp_object_as_long`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L534) | `bool cmp_object_as_long ( const cmp_object_t * obj , int64_t * d )` |
| [`document\binary\cmp_object_as_map`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L547) | `bool cmp_object_as_map ( const cmp_object_t * obj , uint32_t * size )` |
| [`document\binary\cmp_object_as_short`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L532) | `bool cmp_object_as_short ( const cmp_object_t * obj , int16_t * s )` |
| [`document\binary\cmp_object_as_sinteger`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L535) | `bool cmp_object_as_sinteger ( const cmp_object_t * obj , int64_t * d )` |
| [`document\binary\cmp_object_as_str`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L544) | `bool cmp_object_as_str ( const cmp_object_t * obj , uint32_t * size )` |
| [`document\binary\cmp_object_as_uchar`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L536) | `bool cmp_object_as_uchar ( const cmp_object_t * obj , uint8_t * c )` |
| [`document\binary\cmp_object_as_uint`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L538) | `bool cmp_object_as_uint ( const cmp_object_t * obj , uint32_t * i )` |
| [`document\binary\cmp_object_as_uinteger`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L540) | `bool cmp_object_as_uinteger ( const cmp_object_t * obj , uint64_t * u )` |
| [`document\binary\cmp_object_as_ulong`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L539) | `bool cmp_object_as_ulong ( const cmp_object_t * obj , uint64_t * u )` |
| [`document\binary\cmp_object_as_ushort`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L537) | `bool cmp_object_as_ushort ( const cmp_object_t * obj , uint16_t * s )` |
| [`document\binary\cmp_object_is_array`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L527) | `bool cmp_object_is_array ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_bin`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L526) | `bool cmp_object_is_bin ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_bool`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L524) | `bool cmp_object_is_bool ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_char`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L511) | `bool cmp_object_is_char ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_double`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L522) | `bool cmp_object_is_double ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_ext`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L529) | `bool cmp_object_is_ext ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_float`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L521) | `bool cmp_object_is_float ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_int`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L513) | `bool cmp_object_is_int ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_long`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L514) | `bool cmp_object_is_long ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_map`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L528) | `bool cmp_object_is_map ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_nil`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L523) | `bool cmp_object_is_nil ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_short`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L512) | `bool cmp_object_is_short ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_sinteger`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L515) | `bool cmp_object_is_sinteger ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_str`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L525) | `bool cmp_object_is_str ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_uchar`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L516) | `bool cmp_object_is_uchar ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_uint`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L518) | `bool cmp_object_is_uint ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_uinteger`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L520) | `bool cmp_object_is_uinteger ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_ulong`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L519) | `bool cmp_object_is_ulong ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_is_ushort`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L517) | `bool cmp_object_is_ushort ( const cmp_object_t * obj )` |
| [`document\binary\cmp_object_to_bin`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L551) | `bool cmp_object_to_bin ( cmp_ctx_t * ctx , const cmp_object_t * obj , void * data , uint32_t buf_size )` |
| [`document\binary\cmp_object_to_str`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L550) | `bool cmp_object_to_str ( cmp_ctx_t * ctx , const cmp_object_t * obj , char * data , uint32_t buf_size )` |
| [`document\binary\cmp_read_array`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L312) | `bool cmp_read_array ( cmp_ctx_t * ctx , uint32_t * size )` |
| [`document\binary\cmp_read_bin`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L309) | `bool cmp_read_bin ( cmp_ctx_t * ctx , void * data , uint32_t * size )` |
| [`document\binary\cmp_read_bin_size`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L306) | `bool cmp_read_bin_size ( cmp_ctx_t * ctx , uint32_t * size )` |
| [`document\binary\cmp_read_bool`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L288) | `bool cmp_read_bool ( cmp_ctx_t * ctx , bool * b )` |
| [`document\binary\cmp_read_bool_as_u8`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L294) | `bool cmp_read_bool_as_u8 ( cmp_ctx_t * ctx , uint8_t * b )` |
| [`document\binary\cmp_read_char`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L247) | `bool cmp_read_char ( cmp_ctx_t * ctx , int8_t * c )` |
| [`document\binary\cmp_read_decimal`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L281) | `bool cmp_read_decimal ( cmp_ctx_t * ctx , double * d )` |
| [`document\binary\cmp_read_double`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L484) | `bool cmp_read_double ( cmp_ctx_t * ctx , double * d )` |
| [`document\binary\cmp_read_ext`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L321) | `bool cmp_read_ext ( cmp_ctx_t * ctx , int8_t * type , uint32_t * size , void * data )` |
| [`document\binary\cmp_read_ext16`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L501) | `bool cmp_read_ext16 ( cmp_ctx_t * ctx , int8_t * type , uint16_t * size , void * data )` |
| [`document\binary\cmp_read_ext16_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L500) | `bool cmp_read_ext16_marker ( cmp_ctx_t * ctx , int8_t * type , uint16_t * size )` |
| [`document\binary\cmp_read_ext32`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L503) | `bool cmp_read_ext32 ( cmp_ctx_t * ctx , int8_t * type , uint32_t * size , void * data )` |
| [`document\binary\cmp_read_ext32_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L502) | `bool cmp_read_ext32_marker ( cmp_ctx_t * ctx , int8_t * type , uint32_t * size )` |
| [`document\binary\cmp_read_ext8`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L499) | `bool cmp_read_ext8 ( cmp_ctx_t * ctx , int8_t * type , uint8_t * size , void * data )` |
| [`document\binary\cmp_read_ext8_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L498) | `bool cmp_read_ext8_marker ( cmp_ctx_t * ctx , int8_t * type , uint8_t * size )` |
| [`document\binary\cmp_read_ext_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L318) | `bool cmp_read_ext_marker ( cmp_ctx_t * ctx , int8_t * type , uint32_t * size )` |
| [`document\binary\cmp_read_fixext1`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L488) | `bool cmp_read_fixext1 ( cmp_ctx_t * ctx , int8_t * type , void * data )` |
| [`document\binary\cmp_read_fixext16`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L496) | `bool cmp_read_fixext16 ( cmp_ctx_t * ctx , int8_t * type , void * data )` |
| [`document\binary\cmp_read_fixext16_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L495) | `bool cmp_read_fixext16_marker ( cmp_ctx_t * ctx , int8_t * type )` |
| [`document\binary\cmp_read_fixext1_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L487) | `bool cmp_read_fixext1_marker ( cmp_ctx_t * ctx , int8_t * type )` |
| [`document\binary\cmp_read_fixext2`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L490) | `bool cmp_read_fixext2 ( cmp_ctx_t * ctx , int8_t * type , void * data )` |
| [`document\binary\cmp_read_fixext2_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L489) | `bool cmp_read_fixext2_marker ( cmp_ctx_t * ctx , int8_t * type )` |
| [`document\binary\cmp_read_fixext4`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L492) | `bool cmp_read_fixext4 ( cmp_ctx_t * ctx , int8_t * type , void * data )` |
| [`document\binary\cmp_read_fixext4_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L491) | `bool cmp_read_fixext4_marker ( cmp_ctx_t * ctx , int8_t * type )` |
| [`document\binary\cmp_read_fixext8`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L494) | `bool cmp_read_fixext8 ( cmp_ctx_t * ctx , int8_t * type , void * data )` |
| [`document\binary\cmp_read_fixext8_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L493) | `bool cmp_read_fixext8_marker ( cmp_ctx_t * ctx , int8_t * type )` |
| [`document\binary\cmp_read_float`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L483) | `bool cmp_read_float ( cmp_ctx_t * ctx , float * f )` |
| [`document\binary\cmp_read_int`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L253) | `bool cmp_read_int ( cmp_ctx_t * ctx , int32_t * i )` |
| [`document\binary\cmp_read_integer`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L259) | `bool cmp_read_integer ( cmp_ctx_t * ctx , int64_t * d )` |
| [`document\binary\cmp_read_long`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L256) | `bool cmp_read_long ( cmp_ctx_t * ctx , int64_t * d )` |
| [`document\binary\cmp_read_map`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L315) | `bool cmp_read_map ( cmp_ctx_t * ctx , uint32_t * size )` |
| [`document\binary\cmp_read_nfix`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L468) | `bool cmp_read_nfix ( cmp_ctx_t * ctx , int8_t * c )` |
| [`document\binary\cmp_read_nil`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L285) | `bool cmp_read_nil ( cmp_ctx_t * ctx )` |
| [`document\binary\cmp_read_object`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L324) | `bool cmp_read_object ( cmp_ctx_t * ctx , cmp_object_t * obj )` |
| [`document\binary\cmp_read_pfix`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L467) | `bool cmp_read_pfix ( cmp_ctx_t * ctx , uint8_t * c )` |
| [`document\binary\cmp_read_s16`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L472) | `bool cmp_read_s16 ( cmp_ctx_t * ctx , int16_t * s )` |
| [`document\binary\cmp_read_s32`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L473) | `bool cmp_read_s32 ( cmp_ctx_t * ctx , int32_t * i )` |
| [`document\binary\cmp_read_s64`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L474) | `bool cmp_read_s64 ( cmp_ctx_t * ctx , int64_t * l )` |
| [`document\binary\cmp_read_s8`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L471) | `bool cmp_read_s8 ( cmp_ctx_t * ctx , int8_t * c )` |
| [`document\binary\cmp_read_sfix`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L470) | `bool cmp_read_sfix ( cmp_ctx_t * ctx , int8_t * c )` |
| [`document\binary\cmp_read_short`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L250) | `bool cmp_read_short ( cmp_ctx_t * ctx , int16_t * s )` |
| [`document\binary\cmp_read_str`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L303) | `bool cmp_read_str ( cmp_ctx_t * ctx , char * data , uint32_t * size )` |
| [`document\binary\cmp_read_str_size`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L297) | `bool cmp_read_str_size ( cmp_ctx_t * ctx , uint32_t * size )` |
| [`document\binary\cmp_read_u16`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L478) | `bool cmp_read_u16 ( cmp_ctx_t * ctx , uint16_t * s )` |
| [`document\binary\cmp_read_u32`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L479) | `bool cmp_read_u32 ( cmp_ctx_t * ctx , uint32_t * i )` |
| [`document\binary\cmp_read_u64`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L480) | `bool cmp_read_u64 ( cmp_ctx_t * ctx , uint64_t * l )` |
| [`document\binary\cmp_read_u8`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L477) | `bool cmp_read_u8 ( cmp_ctx_t * ctx , uint8_t * c )` |
| [`document\binary\cmp_read_uchar`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L262) | `bool cmp_read_uchar ( cmp_ctx_t * ctx , uint8_t * c )` |
| [`document\binary\cmp_read_ufix`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L476) | `bool cmp_read_ufix ( cmp_ctx_t * ctx , uint8_t * c )` |
| [`document\binary\cmp_read_uint`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L268) | `bool cmp_read_uint ( cmp_ctx_t * ctx , uint32_t * i )` |
| [`document\binary\cmp_read_uinteger`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L274) | `bool cmp_read_uinteger ( cmp_ctx_t * ctx , uint64_t * u )` |
| [`document\binary\cmp_read_ulong`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L271) | `bool cmp_read_ulong ( cmp_ctx_t * ctx , uint64_t * u )` |
| [`document\binary\cmp_read_ushort`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L265) | `bool cmp_read_ushort ( cmp_ctx_t * ctx , uint16_t * s )` |
| [`document\binary\cmp_skip_object`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L336) | `bool cmp_skip_object ( cmp_ctx_t * ctx , cmp_object_t * obj )` |
| [`document\binary\cmp_skip_object_flat`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L353) | `bool cmp_skip_object_flat ( cmp_ctx_t * ctx , cmp_object_t * obj )` |
| [`document\binary\cmp_skip_object_limit`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L386) | `bool cmp_skip_object_limit ( cmp_ctx_t * ctx , cmp_object_t * obj , uint32_t limit ) __attribute__ ( ( deprecated ) )` |
| [`document\binary\cmp_skip_object_no_limit`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L363) | `bool cmp_skip_object_no_limit ( cmp_ctx_t * ctx )` |
| [`document\binary\cmp_strerror`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L148) | `const char * cmp_strerror ( cmp_ctx_t * ctx )` |
| [`document\binary\cmp_version`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L142) | `uint32_t cmp_version ( void )` |
| [`document\binary\cmp_write_array`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L221) | `bool cmp_write_array ( cmp_ctx_t * ctx , uint32_t size )` |
| [`document\binary\cmp_write_array16`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L439) | `bool cmp_write_array16 ( cmp_ctx_t * ctx , uint16_t size )` |
| [`document\binary\cmp_write_array32`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L440) | `bool cmp_write_array32 ( cmp_ctx_t * ctx , uint32_t size )` |
| [`document\binary\cmp_write_bin`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L212) | `bool cmp_write_bin ( cmp_ctx_t * ctx , const void * data , uint32_t size )` |
| [`document\binary\cmp_write_bin16`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L434) | `bool cmp_write_bin16 ( cmp_ctx_t * ctx , const void * data , uint16_t size )` |
| [`document\binary\cmp_write_bin16_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L433) | `bool cmp_write_bin16_marker ( cmp_ctx_t * ctx , uint16_t size )` |
| [`document\binary\cmp_write_bin32`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L436) | `bool cmp_write_bin32 ( cmp_ctx_t * ctx , const void * data , uint32_t size )` |
| [`document\binary\cmp_write_bin32_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L435) | `bool cmp_write_bin32_marker ( cmp_ctx_t * ctx , uint32_t size )` |
| [`document\binary\cmp_write_bin8`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L432) | `bool cmp_write_bin8 ( cmp_ctx_t * ctx , const void * data , uint8_t size )` |
| [`document\binary\cmp_write_bin8_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L431) | `bool cmp_write_bin8_marker ( cmp_ctx_t * ctx , uint8_t size )` |
| [`document\binary\cmp_write_bin_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L218) | `bool cmp_write_bin_marker ( cmp_ctx_t * ctx , uint32_t size )` |
| [`document\binary\cmp_write_bool`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L174) | `bool cmp_write_bool ( cmp_ctx_t * ctx , bool b )` |
| [`document\binary\cmp_write_decimal`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L161) | `bool cmp_write_decimal ( cmp_ctx_t * ctx , double d )` |
| [`document\binary\cmp_write_double`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L419) | `bool cmp_write_double ( cmp_ctx_t * ctx , double d )` |
| [`document\binary\cmp_write_ext`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L227) | `bool cmp_write_ext ( cmp_ctx_t * ctx , int8_t type , uint32_t size , const void * data )` |
| [`document\binary\cmp_write_ext16`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L461) | `bool cmp_write_ext16 ( cmp_ctx_t * ctx , int8_t type , uint16_t size , const void * data )` |
| [`document\binary\cmp_write_ext16_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L460) | `bool cmp_write_ext16_marker ( cmp_ctx_t * ctx , int8_t type , uint16_t size )` |
| [`document\binary\cmp_write_ext32`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L464) | `bool cmp_write_ext32 ( cmp_ctx_t * ctx , int8_t type , uint32_t size , const void * data )` |
| [`document\binary\cmp_write_ext32_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L463) | `bool cmp_write_ext32_marker ( cmp_ctx_t * ctx , int8_t type , uint32_t size )` |
| [`document\binary\cmp_write_ext8`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L458) | `bool cmp_write_ext8 ( cmp_ctx_t * ctx , int8_t type , uint8_t size , const void * data )` |
| [`document\binary\cmp_write_ext8_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L457) | `bool cmp_write_ext8_marker ( cmp_ctx_t * ctx , int8_t type , uint8_t size )` |
| [`document\binary\cmp_write_ext_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L234) | `bool cmp_write_ext_marker ( cmp_ctx_t * ctx , int8_t type , uint32_t size )` |
| [`document\binary\cmp_write_false`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L171) | `bool cmp_write_false ( cmp_ctx_t * ctx )` |
| [`document\binary\cmp_write_fixarray`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L438) | `bool cmp_write_fixarray ( cmp_ctx_t * ctx , uint8_t size )` |
| [`document\binary\cmp_write_fixext1`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L447) | `bool cmp_write_fixext1 ( cmp_ctx_t * ctx , int8_t type , const void * data )` |
| [`document\binary\cmp_write_fixext16`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L455) | `bool cmp_write_fixext16 ( cmp_ctx_t * ctx , int8_t type , const void * data )` |
| [`document\binary\cmp_write_fixext16_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L454) | `bool cmp_write_fixext16_marker ( cmp_ctx_t * ctx , int8_t type )` |
| [`document\binary\cmp_write_fixext1_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L446) | `bool cmp_write_fixext1_marker ( cmp_ctx_t * ctx , int8_t type )` |
| [`document\binary\cmp_write_fixext2`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L449) | `bool cmp_write_fixext2 ( cmp_ctx_t * ctx , int8_t type , const void * data )` |
| [`document\binary\cmp_write_fixext2_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L448) | `bool cmp_write_fixext2_marker ( cmp_ctx_t * ctx , int8_t type )` |
| [`document\binary\cmp_write_fixext4`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L451) | `bool cmp_write_fixext4 ( cmp_ctx_t * ctx , int8_t type , const void * data )` |
| [`document\binary\cmp_write_fixext4_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L450) | `bool cmp_write_fixext4_marker ( cmp_ctx_t * ctx , int8_t type )` |
| [`document\binary\cmp_write_fixext8`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L453) | `bool cmp_write_fixext8 ( cmp_ctx_t * ctx , int8_t type , const void * data )` |
| [`document\binary\cmp_write_fixext8_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L452) | `bool cmp_write_fixext8_marker ( cmp_ctx_t * ctx , int8_t type )` |
| [`document\binary\cmp_write_fixmap`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L442) | `bool cmp_write_fixmap ( cmp_ctx_t * ctx , uint8_t size )` |
| [`document\binary\cmp_write_fixstr`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L423) | `bool cmp_write_fixstr ( cmp_ctx_t * ctx , const char * data , uint8_t size )` |
| [`document\binary\cmp_write_fixstr_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L422) | `bool cmp_write_fixstr_marker ( cmp_ctx_t * ctx , uint8_t size )` |
| [`document\binary\cmp_write_float`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L418) | `bool cmp_write_float ( cmp_ctx_t * ctx , float f )` |
| [`document\binary\cmp_write_integer`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L151) | `bool cmp_write_integer ( cmp_ctx_t * ctx , int64_t d )` |
| [`document\binary\cmp_write_map`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L224) | `bool cmp_write_map ( cmp_ctx_t * ctx , uint32_t size )` |
| [`document\binary\cmp_write_map16`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L443) | `bool cmp_write_map16 ( cmp_ctx_t * ctx , uint16_t size )` |
| [`document\binary\cmp_write_map32`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L444) | `bool cmp_write_map32 ( cmp_ctx_t * ctx , uint32_t size )` |
| [`document\binary\cmp_write_nfix`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L403) | `bool cmp_write_nfix ( cmp_ctx_t * ctx , int8_t c )` |
| [`document\binary\cmp_write_nil`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L165) | `bool cmp_write_nil ( cmp_ctx_t * ctx )` |
| [`document\binary\cmp_write_object`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L237) | `bool cmp_write_object ( cmp_ctx_t * ctx , const cmp_object_t * obj )` |
| [`document\binary\cmp_write_object_v4`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L244) | `bool cmp_write_object_v4 ( cmp_ctx_t * ctx , const cmp_object_t * obj )` |
| [`document\binary\cmp_write_pfix`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L402) | `bool cmp_write_pfix ( cmp_ctx_t * ctx , uint8_t c )` |
| [`document\binary\cmp_write_s16`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L407) | `bool cmp_write_s16 ( cmp_ctx_t * ctx , int16_t s )` |
| [`document\binary\cmp_write_s32`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L408) | `bool cmp_write_s32 ( cmp_ctx_t * ctx , int32_t i )` |
| [`document\binary\cmp_write_s64`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L409) | `bool cmp_write_s64 ( cmp_ctx_t * ctx , int64_t l )` |
| [`document\binary\cmp_write_s8`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L406) | `bool cmp_write_s8 ( cmp_ctx_t * ctx , int8_t c )` |
| [`document\binary\cmp_write_sfix`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L405) | `bool cmp_write_sfix ( cmp_ctx_t * ctx , int8_t c )` |
| [`document\binary\cmp_write_str`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L186) | `bool cmp_write_str ( cmp_ctx_t * ctx , const char * data , uint32_t size )` |
| [`document\binary\cmp_write_str16`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L427) | `bool cmp_write_str16 ( cmp_ctx_t * ctx , const char * data , uint16_t size )` |
| [`document\binary\cmp_write_str16_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L426) | `bool cmp_write_str16_marker ( cmp_ctx_t * ctx , uint16_t size )` |
| [`document\binary\cmp_write_str32`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L429) | `bool cmp_write_str32 ( cmp_ctx_t * ctx , const char * data , uint32_t size )` |
| [`document\binary\cmp_write_str32_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L428) | `bool cmp_write_str32_marker ( cmp_ctx_t * ctx , uint32_t size )` |
| [`document\binary\cmp_write_str8`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L425) | `bool cmp_write_str8 ( cmp_ctx_t * ctx , const char * data , uint8_t size )` |
| [`document\binary\cmp_write_str8_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L424) | `bool cmp_write_str8_marker ( cmp_ctx_t * ctx , uint8_t size )` |
| [`document\binary\cmp_write_str_marker`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L200) | `bool cmp_write_str_marker ( cmp_ctx_t * ctx , uint32_t size )` |
| [`document\binary\cmp_write_str_marker_v4`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L209) | `bool cmp_write_str_marker_v4 ( cmp_ctx_t * ctx , uint32_t size )` |
| [`document\binary\cmp_write_str_v4`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L194) | `bool cmp_write_str_v4 ( cmp_ctx_t * ctx , const char * data , uint32_t size )` |
| [`document\binary\cmp_write_true`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L168) | `bool cmp_write_true ( cmp_ctx_t * ctx )` |
| [`document\binary\cmp_write_u16`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L413) | `bool cmp_write_u16 ( cmp_ctx_t * ctx , uint16_t s )` |
| [`document\binary\cmp_write_u32`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L414) | `bool cmp_write_u32 ( cmp_ctx_t * ctx , uint32_t i )` |
| [`document\binary\cmp_write_u64`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L415) | `bool cmp_write_u64 ( cmp_ctx_t * ctx , uint64_t l )` |
| [`document\binary\cmp_write_u8`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L412) | `bool cmp_write_u8 ( cmp_ctx_t * ctx , uint8_t c )` |
| [`document\binary\cmp_write_u8_as_bool`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L180) | `bool cmp_write_u8_as_bool ( cmp_ctx_t * ctx , uint8_t b )` |
| [`document\binary\cmp_write_ufix`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L411) | `bool cmp_write_ufix ( cmp_ctx_t * ctx , uint8_t c )` |
| [`document\binary\cmp_write_uinteger`](../../third_party/lmx_c99_compact/vendor/cmp/cmp.h#L154) | `bool cmp_write_uinteger ( cmp_ctx_t * ctx , uint64_t u )` |

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
