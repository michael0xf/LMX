# STC

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Группа: `seq`.

<a id="library-base-stc"></a>
## STC

Типизированные шаблоны C-контейнеров, строки, представления и регулярные выражения. Скомпилированное выражение освобождается через cregex_drop.

[Справка библиотеки](../../docs/core_catalog/bindings/base_stc.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_stc.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_stc.lmx)

### Пример

Подсчёт явных захватывающих групп в (a)(b).

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_stc\capi_db858b3d4647e394(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `re` | A cregex successfully compiled from the exact pattern (a)(b) with default flags. |

Условия примера:

- Check compilation success and retain the regex program through the query; release it with cregex\_drop afterward.

В проверке примера ожидается: `2`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_stc.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `stc/cbits.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\c_popcount`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cbits.h#L73) | `STC_INLINE int c_popcount ( uintptr_t x )` |
| [`seq\cbits_clone`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cbits.h#L169) | `STC_INLINE cbits cbits_clone ( cbits other )` |
| [`seq\cbits_copy`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cbits.h#L175) | `STC_INLINE cbits * cbits_copy ( cbits * self , const cbits * other )` |
| [`seq\cbits_drop`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cbits.h#L158) | `STC_INLINE void cbits_drop ( cbits * self )` |
| [`seq\cbits_move`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cbits.h#L203) | `STC_INLINE cbits cbits_move ( cbits * self )` |
| [`seq\cbits_resize`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cbits.h#L184) | `STC_INLINE bool cbits_resize ( cbits * self , const isize size , const bool value )` |
| [`seq\cbits_set_all`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cbits.h#L200) | `STC_INLINE void cbits_set_all ( cbits * self , const bool value )` |
| [`seq\cbits_set_pattern`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cbits.h#L201) | `STC_INLINE void cbits_set_pattern ( cbits * self , const uintptr_t pattern )` |
| [`seq\cbits_size`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cbits.h#L159) | `STC_INLINE isize cbits_size ( const cbits * self )` |
| [`seq\cbits_take`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cbits.h#L161) | `STC_INLINE cbits * cbits_take ( cbits * self , cbits other )` |
| [`seq\cbits_with_pattern`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cbits.h#L215) | `STC_INLINE cbits cbits_with_pattern ( const isize size , const uintptr_t pattern )` |
| [`seq\cbits_with_size`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cbits.h#L209) | `STC_INLINE cbits cbits_with_size ( const isize size , const bool value )` |

#### `stc/common.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\c_basehash_n`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/common.h#L240) | `STC_INLINE size_t c_basehash_n ( const void * key , isize len )` |
| [`seq\c_hash_n`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/common.h#L254) | `STC_INLINE size_t c_hash_n ( const void * key , isize len )` |
| [`seq\c_hash_str`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/common.h#L263) | `STC_INLINE size_t c_hash_str ( const char * str )` |
| [`seq\c_next_pow2`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/common.h#L285) | `STC_INLINE isize c_next_pow2 ( isize n )` |
| [`seq\c_strnstrn`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/common.h#L296) | `STC_INLINE char * c_strnstrn ( const char * str , isize slen , const char * needle , isize nlen )` |

#### `stc/coption.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\coption_get`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coption.h#L108) | `static int coption_get ( coption * opt , int argc , char * argv [ ] , const char * shortopts , const coption_long * longopts )` |
| [`seq\coption_init`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coption.h#L89) | `static inline coption coption_init ( void )` |
| [`seq\coption_permute_`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coption.h#L95) | `static void coption_permute_ ( char * argv [ ] , int j , int n )` |

#### `stc/coroutine.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\GetSystemTimeAsFileTime`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coroutine.h#L375) | `_c_LINKC void GetSystemTimeAsFileTime ( struct _FILETIME * )` |
| [`seq\Sleep`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coroutine.h#L376) | `_c_LINKC void Sleep ( unsigned long )` |
| [`seq\cco_make_timer_sec`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coroutine.h#L405) | `static inline cco_timer cco_make_timer_sec ( double sec )` |
| [`seq\cco_restart_timer`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coroutine.h#L415) | `static inline void cco_restart_timer ( cco_timer * tm )` |
| [`seq\cco_sleep_sec`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coroutine.h#L384) | `static inline void cco_sleep_sec ( double sec )` |
| [`seq\cco_start_timer_sec`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coroutine.h#L410) | `static inline void cco_start_timer_sec ( cco_timer * tm , double sec )` |
| [`seq\cco_taskrunner`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coroutine.h#L241) | `extern int cco_taskrunner ( struct cco_taskrunner * co )` |
| [`seq\cco_time`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coroutine.h#L378) | `static inline double cco_time ( void )` |
| [`seq\cco_timer_elapsed_sec`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coroutine.h#L423) | `static inline double cco_timer_elapsed_sec ( cco_timer * tm )` |
| [`seq\cco_timer_expired`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coroutine.h#L419) | `static inline bool cco_timer_expired ( cco_timer * tm )` |
| [`seq\cco_timer_remaining_sec`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/coroutine.h#L427) | `static inline double cco_timer_remaining_sec ( cco_timer * tm )` |

#### `stc/cregex.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\cregex_captures`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L109) | `int cregex_captures ( const cregex * re )` |
| [`seq\cregex_compile`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L95) | `STC_INLINE int cregex_compile ( cregex * re , const char * pattern )` |
| [`seq\cregex_compile_pro`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L93) | `int cregex_compile_pro ( cregex * re , const char * pattern , int cflags )` |
| [`seq\cregex_drop`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L163) | `void cregex_drop ( cregex * re )` |
| [`seq\cregex_from`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L104) | `STC_INLINE cregex cregex_from ( const char * pattern )` |
| [`seq\cregex_is_match`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L123) | `STC_INLINE bool cregex_is_match ( const cregex * re , const char * input )` |
| [`seq\cregex_make`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L99) | `STC_INLINE cregex cregex_make ( const char * pattern , int cflags )` |
| [`seq\cregex_match`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L120) | `STC_INLINE int cregex_match ( const cregex * re , const char * input , csview match [ ] )` |
| [`seq\cregex_match_aio`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L139) | `int cregex_match_aio ( const char * pattern , const char * input , csview match [ ] )` |
| [`seq\cregex_match_next`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L134) | `STC_INLINE int cregex_match_next ( const cregex * re , const char * input , csview match [ ] )` |
| [`seq\cregex_match_next_sv`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L126) | `STC_INLINE int cregex_match_next_sv ( const cregex * re , csview input , csview match [ ] )` |
| [`seq\cregex_match_pro`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L113) | `int cregex_match_pro ( const cregex * re , const char * input , csview match [ ] , int mflags )` |
| [`seq\cregex_match_sv`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L115) | `STC_INLINE int cregex_match_sv ( const cregex * re , csview input , csview match [ ] )` |
| [`seq\cregex_replace`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L147) | `STC_INLINE cstr cregex_replace ( const cregex * re , const char * input , const char * replace )` |
| [`seq\cregex_replace_aio`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L157) | `STC_INLINE cstr cregex_replace_aio ( const char * pattern , const char * input , const char * replace )` |
| [`seq\cregex_replace_aio_pro`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L154) | `cstr cregex_replace_aio_pro ( const char * pattern , csview input , const char * replace , int count , bool ( * transform ) ( int group , csview match , cstr * result ) , int crflags )` |
| [`seq\cregex_replace_pro`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/cregex.h#L143) | `cstr cregex_replace_pro ( const cregex * re , csview input , const char * replace , int count , bool ( * transform ) ( int group , csview match , cstr * result ) , int rflags )` |

#### `stc/csview.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\csview_advance`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L36) | `csview_iter csview_advance ( csview_iter it , isize u8pos )` |
| [`seq\csview_begin`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L109) | `STC_INLINE csview_iter csview_begin ( const csview * self )` |
| [`seq\csview_clear`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L48) | `STC_INLINE void csview_clear ( csview * self )` |
| [`seq\csview_cmp`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L143) | `STC_INLINE int csview_cmp ( const csview * x , const csview * y )` |
| [`seq\csview_contains`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L69) | `STC_INLINE bool csview_contains ( csview sv , const char * str )` |
| [`seq\csview_end`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L114) | `STC_INLINE csview_iter csview_end ( const csview * self )` |
| [`seq\csview_ends_with`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L77) | `STC_INLINE bool csview_ends_with ( csview sv , const char * str )` |
| [`seq\csview_eq`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L149) | `STC_INLINE bool csview_eq ( const csview * x , const csview * y )` |
| [`seq\csview_equals`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L55) | `STC_INLINE bool csview_equals ( csview sv , const char * str )` |
| [`seq\csview_equals_sv`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L52) | `STC_INLINE bool csview_equals_sv ( csview sv1 , csview sv2 )` |
| [`seq\csview_find`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L66) | `STC_INLINE isize csview_find ( csview sv , const char * str )` |
| [`seq\csview_find_sv`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L61) | `STC_INLINE isize csview_find_sv ( csview sv , csview search )` |
| [`seq\csview_from`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L43) | `STC_INLINE csview csview_from ( const char * str )` |
| [`seq\csview_hash`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L58) | `STC_INLINE size_t csview_hash ( const csview * self )` |
| [`seq\csview_icmp`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L163) | `STC_INLINE int csview_icmp ( const csview * x , const csview * y )` |
| [`seq\csview_iends_with`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L171) | `STC_INLINE bool csview_iends_with ( csview sv , const char * str )` |
| [`seq\csview_ieq`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L160) | `STC_INLINE bool csview_ieq ( const csview * x , const csview * y )` |
| [`seq\csview_iequals`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L157) | `STC_INLINE bool csview_iequals ( csview sv , const char * str )` |
| [`seq\csview_iequals_sv`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L154) | `STC_INLINE bool csview_iequals_sv ( csview sv1 , csview sv2 )` |
| [`seq\csview_is_empty`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L50) | `STC_INLINE bool csview_is_empty ( csview sv )` |
| [`seq\csview_istarts_with`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L166) | `STC_INLINE bool csview_istarts_with ( csview sv , const char * str )` |
| [`seq\csview_next`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L117) | `STC_INLINE void csview_next ( csview_iter * it )` |
| [`seq\csview_size`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L49) | `STC_INLINE isize csview_size ( csview sv )` |
| [`seq\csview_slice`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L89) | `STC_INLINE csview csview_slice ( csview sv , isize p1 , isize p2 )` |
| [`seq\csview_starts_with`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L72) | `STC_INLINE bool csview_starts_with ( csview sv , const char * str )` |
| [`seq\csview_subview`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L82) | `STC_INLINE csview csview_subview ( csview sv , isize pos , isize len )` |
| [`seq\csview_subview_pro`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L37) | `csview csview_subview_pro ( csview sv , isize pos , isize n )` |
| [`seq\csview_tail`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L105) | `STC_INLINE csview csview_tail ( csview sv , isize len )` |
| [`seq\csview_token`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L38) | `csview csview_token ( csview sv , const char * sep , isize * pos )` |
| [`seq\csview_trim`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L102) | `STC_INLINE csview csview_trim ( csview sv )` |
| [`seq\csview_trim_end`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L99) | `STC_INLINE csview csview_trim_end ( csview sv )` |
| [`seq\csview_trim_start`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L96) | `STC_INLINE csview csview_trim_start ( csview sv )` |
| [`seq\csview_u8_at`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L41) | `csview_iter csview_u8_at ( csview sv , isize u8pos )` |
| [`seq\csview_u8_from`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L124) | `STC_INLINE csview csview_u8_from ( const char * str , isize u8pos , isize u8len )` |
| [`seq\csview_u8_size`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L127) | `STC_INLINE isize csview_u8_size ( csview sv )` |
| [`seq\csview_u8_subview`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L39) | `csview csview_u8_subview ( csview sv , isize u8pos , isize u8len )` |
| [`seq\csview_u8_tail`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L40) | `csview csview_u8_tail ( csview sv , isize u8len )` |
| [`seq\csview_u8_valid`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L130) | `STC_INLINE bool csview_u8_valid ( csview sv )` |
| [`seq\csview_with_n`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/csview.h#L45) | `STC_INLINE csview csview_with_n ( const char * str , isize n )` |

#### `stc/random.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\crand32_from`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L185) | `STC_INLINE crand32 crand32_from ( uint32_t seed )` |
| [`seq\crand32_make_uniform`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L202) | `STC_INLINE crand32_uniform_dist crand32_make_uniform ( int32_t low , int32_t high )` |
| [`seq\crand32_real`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L191) | `STC_INLINE double crand32_real ( void )` |
| [`seq\crand32_real_r`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L174) | `STC_INLINE double crand32_real_r ( crand32 * rng , uint32_t stream )` |
| [`seq\crand32_seed`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L182) | `STC_INLINE void crand32_seed ( uint32_t seed )` |
| [`seq\crand32_seed_r`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L156) | `STC_INLINE void crand32_seed_r ( crand32 * rng , uint32_t seed )` |
| [`seq\crand32_uint`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L188) | `STC_INLINE uint32_t crand32_uint ( void )` |
| [`seq\crand32_uint_r`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L165) | `STC_INLINE uint32_t crand32_uint_r ( crand32 * rng , uint32_t stream )` |
| [`seq\crand32_uniform`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L217) | `STC_INLINE int64_t crand32_uniform ( crand32_uniform_dist * d )` |
| [`seq\crand32_uniform_r`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L209) | `STC_INLINE int32_t crand32_uniform_r ( crand32 * rng , uint32_t stream , crand32_uniform_dist * d )` |
| [`seq\crand64_from`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L102) | `STC_INLINE crand64 crand64_from ( uint64_t seed )` |
| [`seq\crand64_make_uniform`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L119) | `STC_INLINE crand64_uniform_dist crand64_make_uniform ( int64_t low , int64_t high )` |
| [`seq\crand64_normal`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L43) | `STC_API double crand64_normal ( crand64_normal_dist * d )` |
| [`seq\crand64_normal_r`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L44) | `STC_API double crand64_normal_r ( crand64 * rng , uint64_t stream , crand64_normal_dist * d )` |
| [`seq\crand64_real`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L108) | `STC_INLINE double crand64_real ( void )` |
| [`seq\crand64_real_r`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L91) | `STC_INLINE double crand64_real_r ( crand64 * rng , uint64_t stream )` |
| [`seq\crand64_seed`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L99) | `STC_INLINE void crand64_seed ( uint64_t seed )` |
| [`seq\crand64_seed_r`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L73) | `STC_INLINE void crand64_seed_r ( crand64 * rng , uint64_t seed )` |
| [`seq\crand64_uint`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L105) | `STC_INLINE uint64_t crand64_uint ( void )` |
| [`seq\crand64_uint_r`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L82) | `STC_INLINE uint64_t crand64_uint_r ( crand64 * rng , uint64_t stream )` |
| [`seq\crand64_uniform`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L149) | `STC_INLINE int64_t crand64_uniform ( crand64_uniform_dist * d )` |
| [`seq\crand64_uniform_r`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/random.h#L139) | `STC_INLINE int64_t crand64_uniform_r ( crand64 * rng , uint64_t stream , crand64_uniform_dist * d )` |

#### `stc/zsview.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\zsview_advance`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L132) | `STC_INLINE zsview_iter zsview_advance ( zsview_iter it , isize u8pos )` |
| [`seq\zsview_begin`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L118) | `STC_INLINE zsview_iter zsview_begin ( const zsview * self )` |
| [`seq\zsview_clear`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L40) | `STC_INLINE void zsview_clear ( zsview * self )` |
| [`seq\zsview_cmp`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L144) | `STC_INLINE int zsview_cmp ( const zsview * x , const zsview * y )` |
| [`seq\zsview_contains`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L56) | `STC_INLINE bool zsview_contains ( zsview zs , const char * str )` |
| [`seq\zsview_end`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L122) | `STC_INLINE zsview_iter zsview_end ( const zsview * self )` |
| [`seq\zsview_ends_with`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L64) | `STC_INLINE bool zsview_ends_with ( zsview zs , const char * str )` |
| [`seq\zsview_eq`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L147) | `STC_INLINE bool zsview_eq ( const zsview * x , const zsview * y )` |
| [`seq\zsview_equals`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L46) | `STC_INLINE bool zsview_equals ( zsview zs , const char * str )` |
| [`seq\zsview_find`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L51) | `STC_INLINE isize zsview_find ( zsview zs , const char * search )` |
| [`seq\zsview_from`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L38) | `STC_INLINE zsview zsview_from ( const char * str )` |
| [`seq\zsview_from_pos`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L69) | `STC_INLINE zsview zsview_from_pos ( zsview zs , isize pos )` |
| [`seq\zsview_hash`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L141) | `STC_INLINE size_t zsview_hash ( const zsview * self )` |
| [`seq\zsview_icmp`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L150) | `STC_INLINE int zsview_icmp ( const zsview * x , const zsview * y )` |
| [`seq\zsview_iends_with`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L164) | `STC_INLINE bool zsview_iends_with ( zsview zs , const char * str )` |
| [`seq\zsview_ieq`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L153) | `STC_INLINE bool zsview_ieq ( const zsview * x , const zsview * y )` |
| [`seq\zsview_iequals`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L158) | `STC_INLINE bool zsview_iequals ( zsview zs , const char * str )` |
| [`seq\zsview_is_empty`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L44) | `STC_INLINE bool zsview_is_empty ( zsview zs )` |
| [`seq\zsview_istarts_with`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L161) | `STC_INLINE bool zsview_istarts_with ( zsview zs , const char * str )` |
| [`seq\zsview_next`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L126) | `STC_INLINE void zsview_next ( zsview_iter * it )` |
| [`seq\zsview_size`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L43) | `STC_INLINE isize zsview_size ( zsview zs )` |
| [`seq\zsview_starts_with`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L59) | `STC_INLINE bool zsview_starts_with ( zsview zs , const char * str )` |
| [`seq\zsview_subview`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L74) | `STC_INLINE csview zsview_subview ( zsview zs , isize pos , isize len )` |
| [`seq\zsview_sv`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L41) | `STC_INLINE csview zsview_sv ( zsview zs )` |
| [`seq\zsview_tail`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L80) | `STC_INLINE zsview zsview_tail ( zsview zs , isize len )` |
| [`seq\zsview_u8_at`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L103) | `STC_INLINE zsview_iter zsview_u8_at ( zsview zs , isize u8pos )` |
| [`seq\zsview_u8_from_pos`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L89) | `STC_INLINE zsview zsview_u8_from_pos ( zsview zs , isize u8pos )` |
| [`seq\zsview_u8_size`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L110) | `STC_INLINE isize zsview_u8_size ( zsview zs )` |
| [`seq\zsview_u8_subview`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L100) | `STC_INLINE csview zsview_u8_subview ( zsview zs , isize u8pos , isize u8len )` |
| [`seq\zsview_u8_tail`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L92) | `STC_INLINE zsview zsview_u8_tail ( zsview zs , isize u8len )` |
| [`seq\zsview_u8_valid`](../../third_party/lmx_c99_compact/vendor/stc/include/stc/zsview.h#L113) | `STC_INLINE bool zsview_u8_valid ( zsview zs )` |

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
