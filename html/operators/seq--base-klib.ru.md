# klib

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Группа: `seq`.

<a id="library-base-klib"></a>
## klib

Компактные C-утилиты, контейнеры и численные операции. Макросы контейнеров порождают отдельные типы; в примере используется обычная скалярная математическая функция.

[Справка библиотеки](../../docs/core_catalog/bindings/base_klib.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_klib.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_klib.lmx)

### Пример

Вычисление дополнительной функции ошибок в нуле.

```lmx
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: C99Direct_capi_1d8797c65cb29796\invoke(x := x)
```

Ожидаемое значение в проверке примера: `1.0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_klib.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `klib/bgzf.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\bgzf_check_EOF`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L143) | Check if the BGZF end-of-file (EOF) marker is present `int bgzf_check_EOF ( BGZF * fp )` |
| [`seq\bgzf_close`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L92) | Close the BGZF and free all associated resources. `int bgzf_close ( BGZF * fp )` |
| [`seq\bgzf_dopen`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L77) | Open an existing file descriptor for reading or writing. `BGZF * bgzf_dopen ( int fd , const char * mode )` |
| [`seq\bgzf_flush`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L117) | Write the data in the buffer to the file. `int bgzf_flush ( BGZF * fp )` |
| [`seq\bgzf_flush_try`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L168) | Flush the file if the remaining buffer size is smaller than \_size\_ `int bgzf_flush_try ( BGZF * fp , ssize_t size )` |
| [`seq\bgzf_getc`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L175) | Read one byte from a BGZF file. `int bgzf_getc ( BGZF * fp )` |
| [`seq\bgzf_getline`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L185) | Read one line from a BGZF file. `int bgzf_getline ( BGZF * fp , int delim , kstring_t * str )` |
| [`seq\bgzf_is_bgzf`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L151) | Check if a file is in the BGZF format `int bgzf_is_bgzf ( const char * fn )` |
| [`seq\bgzf_open`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L84) | Open the specified file for reading or writing. `BGZF * bgzf_open ( const char * path , const char * mode )` |
| [`seq\bgzf_read`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L102) | Read up to \_length\_ bytes from the file storing into \_data\_. `ssize_t bgzf_read ( BGZF * fp , void * data , ssize_t length )` |
| [`seq\bgzf_read_block`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L190) | Read the next BGZF block. `int bgzf_read_block ( BGZF * fp )` |
| [`seq\bgzf_seek`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L135) | Set the file to read from the location specified by \_pos\_. `int64_t bgzf_seek ( BGZF * fp , int64_t pos , int whence )` |
| [`seq\bgzf_set_cache_size`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L163) | Set the cache size. `void bgzf_set_cache_size ( BGZF * fp , int size )` |
| [`seq\bgzf_write`](../../third_party/lmx_c99_compact/vendor/klib/bgzf.h#L112) | Write \_length\_ bytes from \_data\_ to the file. `ssize_t bgzf_write ( BGZF * fp , const void * data , ssize_t length )` |

#### `klib/kalloc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\kcalloc`](../../third_party/lmx_c99_compact/vendor/klib/kalloc.h#L17) | `void * kcalloc ( void * km , size_t count , size_t size )` |
| [`seq\kfree`](../../third_party/lmx_c99_compact/vendor/klib/kalloc.h#L18) | `void kfree ( void * km , void * ptr )` |
| [`seq\km_destroy`](../../third_party/lmx_c99_compact/vendor/klib/kalloc.h#L22) | `void km_destroy ( void * km )` |
| [`seq\km_init`](../../third_party/lmx_c99_compact/vendor/klib/kalloc.h#L20) | `void * km_init ( void )` |
| [`seq\km_init2`](../../third_party/lmx_c99_compact/vendor/klib/kalloc.h#L21) | `void * km_init2 ( void * km_par , size_t min_core_size )` |
| [`seq\km_stat`](../../third_party/lmx_c99_compact/vendor/klib/kalloc.h#L23) | `void km_stat ( const void * _km , km_stat_t * s )` |
| [`seq\km_stat_print`](../../third_party/lmx_c99_compact/vendor/klib/kalloc.h#L24) | `void km_stat_print ( const void * km )` |
| [`seq\kmalloc`](../../third_party/lmx_c99_compact/vendor/klib/kalloc.h#L14) | `void * kmalloc ( void * km , size_t size )` |
| [`seq\krealloc`](../../third_party/lmx_c99_compact/vendor/klib/kalloc.h#L15) | `void * krealloc ( void * km , void * ptr , size_t size )` |
| [`seq\krelocate`](../../third_party/lmx_c99_compact/vendor/klib/kalloc.h#L16) | `void * krelocate ( void * km , void * ap , size_t n_bytes )` |

#### `klib/kbarena.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\kba_alloc`](../../third_party/lmx_c99_compact/vendor/klib/kbarena.h#L31) | Allocate memory from a blocked arena `void * kba_alloc ( void * kba , unsigned len , unsigned aln )` |
| [`seq\kba_capacity`](../../third_party/lmx_c99_compact/vendor/klib/kbarena.h#L40) | Get the capacity in byte `size_t kba_capacity ( const void * ba_ )` |
| [`seq\kba_destroy`](../../third_party/lmx_c99_compact/vendor/klib/kbarena.h#L20) | Destroy a blocked arena `void kba_destroy ( void * kba )` |
| [`seq\kba_init`](../../third_party/lmx_c99_compact/vendor/klib/kbarena.h#L17) | Initialize a blocked arena `void * kba_init ( unsigned blen )` |
| [`seq\kba_restore`](../../third_party/lmx_c99_compact/vendor/klib/kbarena.h#L37) | Restore the state (effectively free all memory allocated after the pairing save) `int kba_restore ( void * kba )` |
| [`seq\kba_save`](../../third_party/lmx_c99_compact/vendor/klib/kbarena.h#L34) | `int kba_save ( void * kba )` |

#### `klib/kbit.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\kbi_DNAcount64`](../../third_party/lmx_c99_compact/vendor/klib/kbit.h#L13) | `static inline uint64_t kbi_DNAcount64 ( uint64_t y , int c )` |
| [`seq\kbi_popcount64`](../../third_party/lmx_c99_compact/vendor/klib/kbit.h#L6) | `static inline uint64_t kbi_popcount64 ( uint64_t y )` |

#### `klib/keigen.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\ke_core_sstq`](../../third_party/lmx_c99_compact/vendor/klib/keigen.h#L47) | Compute eigenvalues and eigenvectors for a tridiagonal matrix `int ke_core_sstq ( int n , double * b , double * c , double * q , int cal_ev , double eps , int l )` |
| [`seq\ke_core_strq`](../../third_party/lmx_c99_compact/vendor/klib/keigen.h#L32) | Transform a real symmetric matrix to a tridiagonal matrix `void ke_core_strq ( int n , double * q , double * b , double * c )` |
| [`seq\ke_eigen_sd`](../../third_party/lmx_c99_compact/vendor/klib/keigen.h#L22) | Compute eigenvalues/vectors for a dense symmetric matrix `int ke_eigen_sd ( int n , double * a , double * v , int cal_ev , double eps , int max_iter )` |

#### `klib/ketopt.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\ketopt`](../../third_party/lmx_c99_compact/vendor/klib/ketopt.h#L56) | Parse command-line options and arguments `static int ketopt ( ketopt_t * s , int argc , char * argv [ ] , int permute , const char * ostr , const ko_longopt_t * longopts )` |
| [`seq\ketopt_permute`](../../third_party/lmx_c99_compact/vendor/klib/ketopt.h#L27) | `static void ketopt_permute ( char * argv [ ] , int j , int n )` |

#### `klib/kexpr.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\ke_destroy`](../../third_party/lmx_c99_compact/vendor/klib/kexpr.h#L35) | `void ke_destroy ( kexpr_t * ke )` |
| [`seq\ke_eval`](../../third_party/lmx_c99_compact/vendor/klib/kexpr.h#L57) | `int ke_eval ( const kexpr_t * ke , int64_t * _i , double * _r , const char * * _s , int * ret_type )` |
| [`seq\ke_eval_int`](../../third_party/lmx_c99_compact/vendor/klib/kexpr.h#L58) | `int64_t ke_eval_int ( const kexpr_t * ke , int * err )` |
| [`seq\ke_eval_real`](../../third_party/lmx_c99_compact/vendor/klib/kexpr.h#L59) | `double ke_eval_real ( const kexpr_t * ke , int * err )` |
| [`seq\ke_parse`](../../third_party/lmx_c99_compact/vendor/klib/kexpr.h#L32) | `kexpr_t * ke_parse ( const char * _s , int * err )` |
| [`seq\ke_print`](../../third_party/lmx_c99_compact/vendor/klib/kexpr.h#L62) | `void ke_print ( const kexpr_t * ke )` |
| [`seq\ke_set_default_func`](../../third_party/lmx_c99_compact/vendor/klib/kexpr.h#L51) | `int ke_set_default_func ( kexpr_t * ke )` |
| [`seq\ke_set_int`](../../third_party/lmx_c99_compact/vendor/klib/kexpr.h#L38) | `int ke_set_int ( kexpr_t * ke , const char * var , int64_t x )` |
| [`seq\ke_set_real`](../../third_party/lmx_c99_compact/vendor/klib/kexpr.h#L41) | `int ke_set_real ( kexpr_t * ke , const char * var , double x )` |
| [`seq\ke_set_real_func1`](../../third_party/lmx_c99_compact/vendor/klib/kexpr.h#L47) | `int ke_set_real_func1 ( kexpr_t * ke , const char * name , double ( * func ) ( double ) )` |
| [`seq\ke_set_real_func2`](../../third_party/lmx_c99_compact/vendor/klib/kexpr.h#L48) | `int ke_set_real_func2 ( kexpr_t * ke , const char * name , double ( * func ) ( double , double ) )` |
| [`seq\ke_set_str`](../../third_party/lmx_c99_compact/vendor/klib/kexpr.h#L44) | `int ke_set_str ( kexpr_t * ke , const char * var , const char * x )` |
| [`seq\ke_unset`](../../third_party/lmx_c99_compact/vendor/klib/kexpr.h#L54) | `void ke_unset ( kexpr_t * e )` |

#### `klib/khashl.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\kh_hash_bytes`](../../third_party/lmx_c99_compact/vendor/klib/khashl.h#L474) | `static kh_inline khint_t kh_hash_bytes ( int len , const unsigned char * s )` |
| [`seq\kh_hash_str`](../../third_party/lmx_c99_compact/vendor/klib/khashl.h#L466) | `static kh_inline khint_t kh_hash_str ( kh_cstr_t s )` |
| [`seq\kh_hash_uint32`](../../third_party/lmx_c99_compact/vendor/klib/khashl.h#L448) | `static kh_inline khint_t kh_hash_uint32 ( khint_t x )` |
| [`seq\kh_hash_uint64`](../../third_party/lmx_c99_compact/vendor/klib/khashl.h#L457) | `static kh_inline khint_t kh_hash_uint64 ( khint64_t x )` |

#### `klib/khmm.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\calloc2`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L97) | `static inline void * * calloc2 ( int n_row , int n_col , int size )` |
| [`seq\hmm_Q`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L89) | `FLOAT hmm_Q ( const hmm_par_t * hp , const hmm_exp_t * he )` |
| [`seq\hmm_Q0`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L90) | `FLOAT hmm_Q0 ( const hmm_par_t * hp , hmm_exp_t * he )` |
| [`seq\hmm_Viterbi`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L74) | `FLOAT hmm_Viterbi ( const hmm_par_t * hp , hmm_data_t * hd )` |
| [`seq\hmm_add_expect`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L87) | `void hmm_add_expect ( const hmm_exp_t * he0 , hmm_exp_t * he1 )` |
| [`seq\hmm_backward`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L77) | `void hmm_backward ( const hmm_par_t * hp , hmm_data_t * hd )` |
| [`seq\hmm_delete_data`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L69) | `void hmm_delete_data ( hmm_data_t * hd )` |
| [`seq\hmm_delete_exp`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L72) | `void hmm_delete_exp ( hmm_exp_t * he )` |
| [`seq\hmm_delete_par`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L66) | `void hmm_delete_par ( hmm_par_t * hp )` |
| [`seq\hmm_expect`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L85) | `hmm_exp_t * hmm_expect ( const hmm_par_t * hp , const hmm_data_t * hd )` |
| [`seq\hmm_forward`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L76) | `void hmm_forward ( const hmm_par_t * hp , hmm_data_t * hd )` |
| [`seq\hmm_lk`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L79) | `FLOAT hmm_lk ( const hmm_data_t * hd )` |
| [`seq\hmm_new_data`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L68) | `hmm_data_t * hmm_new_data ( int L , const char * seq , const hmm_par_t * hp )` |
| [`seq\hmm_new_exp`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L71) | `hmm_exp_t * hmm_new_exp ( const hmm_par_t * hp )` |
| [`seq\hmm_new_par`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L65) | `hmm_par_t * hmm_new_par ( int m , int n )` |
| [`seq\hmm_post_decode`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L83) | `void hmm_post_decode ( const hmm_par_t * hp , hmm_data_t * hd )` |
| [`seq\hmm_post_state`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L81) | `FLOAT hmm_post_state ( const hmm_par_t * hp , const hmm_data_t * hd , int u , FLOAT * prob )` |
| [`seq\hmm_pre_backward`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L75) | `void hmm_pre_backward ( hmm_par_t * hp )` |
| [`seq\hmm_simulate`](../../third_party/lmx_c99_compact/vendor/klib/khmm.h#L92) | `char * hmm_simulate ( const hmm_par_t * hp , int L )` |

#### `klib/kmath.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\kf_betai`](../../third_party/lmx_c99_compact/vendor/klib/kmath.h#L32) | `double kf_betai ( double a , double b , double x )` |
| [`seq\kf_erfc`](../../third_party/lmx_c99_compact/vendor/klib/kmath.h#L29) | `double kf_erfc ( double x )` |
| [`seq\kf_gammap`](../../third_party/lmx_c99_compact/vendor/klib/kmath.h#L30) | `double kf_gammap ( double s , double z )` |
| [`seq\kf_gammaq`](../../third_party/lmx_c99_compact/vendor/klib/kmath.h#L31) | `double kf_gammaq ( double s , double z )` |
| [`seq\kf_lgamma`](../../third_party/lmx_c99_compact/vendor/klib/kmath.h#L28) | `double kf_lgamma ( double z )` |
| [`seq\kmin_brent`](../../third_party/lmx_c99_compact/vendor/klib/kmath.h#L22) | `double kmin_brent ( kmin1_f func , double a , double b , void * data , double tol , double * xmin )` |
| [`seq\kmin_hj`](../../third_party/lmx_c99_compact/vendor/klib/kmath.h#L21) | `double kmin_hj ( kmin_f func , int n , double * x , void * data , double r , double eps , int max_calls )` |

#### `klib/kmempool.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\kmp_alloc`](../../third_party/lmx_c99_compact/vendor/klib/kmempool.h#L10) | `void * kmp_alloc ( void * mp )` |
| [`seq\kmp_destroy`](../../third_party/lmx_c99_compact/vendor/klib/kmempool.h#L9) | `void kmp_destroy ( void * mp )` |
| [`seq\kmp_free`](../../third_party/lmx_c99_compact/vendor/klib/kmempool.h#L11) | `void kmp_free ( void * mp , void * p )` |
| [`seq\kmp_init`](../../third_party/lmx_c99_compact/vendor/klib/kmempool.h#L8) | `void * kmp_init ( unsigned sz )` |

#### `klib/knetfile.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\knet_close`](../../third_party/lmx_c99_compact/vendor/klib/knetfile.h#L69) | `int knet_close ( knetFile * fp )` |
| [`seq\knet_dopen`](../../third_party/lmx_c99_compact/vendor/klib/knetfile.h#L56) | `knetFile * knet_dopen ( int fd , const char * mode )` |
| [`seq\knet_open`](../../third_party/lmx_c99_compact/vendor/klib/knetfile.h#L51) | `knetFile * knet_open ( const char * fn , const char * mode )` |
| [`seq\knet_read`](../../third_party/lmx_c99_compact/vendor/klib/knetfile.h#L62) | `off_t knet_read ( knetFile * fp , void * buf , off_t len )` |
| [`seq\knet_seek`](../../third_party/lmx_c99_compact/vendor/klib/knetfile.h#L68) | `off_t knet_seek ( knetFile * fp , int64_t off , int whence )` |
| [`seq\knet_win32_destroy`](../../third_party/lmx_c99_compact/vendor/klib/knetfile.h#L48) | `void knet_win32_destroy ( )` |
| [`seq\knet_win32_init`](../../third_party/lmx_c99_compact/vendor/klib/knetfile.h#L47) | `int knet_win32_init ( )` |

#### `klib/knhx.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\kn_format`](../../third_party/lmx_c99_compact/vendor/klib/knhx.h#L29) | `void kn_format ( const knhx1_t * node , int root , kstring_t * s )` |
| [`seq\kn_parse`](../../third_party/lmx_c99_compact/vendor/klib/knhx.h#L28) | `knhx1_t * kn_parse ( const char * nhx , int * _n , int * _error )` |

#### `klib/krng.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\kr_drand_r`](../../third_party/lmx_c99_compact/vendor/klib/krng.h#L47) | `static inline double kr_drand_r ( krng_t * r )` |
| [`seq\kr_jump_r`](../../third_party/lmx_c99_compact/vendor/klib/krng.h#L27) | `static inline void kr_jump_r ( krng_t * r )` |
| [`seq\kr_rand_r`](../../third_party/lmx_c99_compact/vendor/klib/krng.h#L16) | `static inline uint64_t kr_rand_r ( krng_t * r )` |
| [`seq\kr_splitmix64`](../../third_party/lmx_c99_compact/vendor/klib/krng.h#L8) | `static inline uint64_t kr_splitmix64 ( uint64_t x )` |
| [`seq\kr_srand_r`](../../third_party/lmx_c99_compact/vendor/klib/krng.h#L41) | `static inline void kr_srand_r ( krng_t * r , uint64_t seed )` |

#### `klib/kson.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\kson_by_index`](../../third_party/lmx_c99_compact/vendor/klib/kson.h#L58) | `static inline const kson_node_t * kson_by_index ( const kson_node_t * p , long i )` |
| [`seq\kson_by_key`](../../third_party/lmx_c99_compact/vendor/klib/kson.h#L46) | `static inline const kson_node_t * kson_by_key ( const kson_node_t * p , const char * key )` |
| [`seq\kson_by_path`](../../third_party/lmx_c99_compact/vendor/klib/kson.h#L37) | `const kson_node_t * kson_by_path ( const kson_node_t * root , int path_len , ... )` |
| [`seq\kson_destroy`](../../third_party/lmx_c99_compact/vendor/klib/kson.h#L36) | `void kson_destroy ( kson_t * kson )` |
| [`seq\kson_format`](../../third_party/lmx_c99_compact/vendor/klib/kson.h#L38) | `void kson_format ( const kson_node_t * root )` |
| [`seq\kson_parse`](../../third_party/lmx_c99_compact/vendor/klib/kson.h#L35) | `kson_t * kson_parse ( const char * json )` |

#### `klib/kstring.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\kgetline`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L90) | `int kgetline ( kstring_t * s , kgets_func * fgets , void * fp )` |
| [`seq\kmemmem`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L77) | `void * kmemmem ( const void * _str , int n , const void * _pat , int m , int * * _prep )` |
| [`seq\kputc`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L154) | `static inline int kputc ( int c , kstring_t * s )` |
| [`seq\kputc_`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L170) | `static inline int kputc_ ( int c , kstring_t * s )` |
| [`seq\kputl`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L244) | `static inline int kputl ( long c , kstring_t * s )` |
| [`seq\kputs`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L149) | `static inline int kputs ( const char * p , kstring_t * s )` |
| [`seq\kputsn`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L132) | `static inline int kputsn ( const char * p , int l , kstring_t * s )` |
| [`seq\kputsn_`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L185) | `static inline int kputsn_ ( const void * p , int l , kstring_t * s )` |
| [`seq\kputuw`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L223) | `static inline int kputuw ( unsigned c , kstring_t * s )` |
| [`seq\kputw`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L201) | `static inline int kputw ( int c , kstring_t * s )` |
| [`seq\ks_len`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L115) | `static inline size_t ks_len ( kstring_t * s )` |
| [`seq\ks_release`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L124) | `static inline char * ks_release ( kstring_t * s )` |
| [`seq\ks_resize`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L96) | `static inline int ks_resize ( kstring_t * s , size_t size )` |
| [`seq\ks_str`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L110) | `static inline char * ks_str ( kstring_t * s )` |
| [`seq\ksplit`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L270) | `static inline int * ksplit ( kstring_t * s , int delimiter , int * n )` |
| [`seq\ksplit_core`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L74) | `int ksplit_core ( char * s , int delimiter , int * _max , int * * _offsets )` |
| [`seq\ksprintf`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L73) | `int ksprintf ( kstring_t * s , const char * fmt , ... ) KS_ATTR_PRINTF ( 2 , 3 )` |
| [`seq\kstrnstr`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L76) | `char * kstrnstr ( const char * str , const char * pat , int n , int * * _prep )` |
| [`seq\kstrstr`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L75) | `char * kstrstr ( const char * str , const char * pat , int * * _prep )` |
| [`seq\kstrtok`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L83) | kstrtok() is similar to strtok\_r() except that str is not modified and both str and sep can be NULL. `char * kstrtok ( const char * str , const char * sep , ks_tokaux_t * aux )` |
| [`seq\kvsprintf`](../../third_party/lmx_c99_compact/vendor/klib/kstring.h#L72) | `int kvsprintf ( kstring_t * s , const char * fmt , va_list ap ) KS_ATTR_PRINTF ( 2 , 0 )` |

#### `klib/kthread.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\kt_for`](../../third_party/lmx_c99_compact/vendor/klib/kthread.h#L8) | `void kt_for ( int n_threads , void ( * func ) ( void * , long , int ) , void * data , long n )` |
| [`seq\kt_forpool`](../../third_party/lmx_c99_compact/vendor/klib/kthread.h#L13) | `void kt_forpool ( void * _fp , void ( * func ) ( void * , long , int ) , void * data , long n )` |
| [`seq\kt_forpool_destroy`](../../third_party/lmx_c99_compact/vendor/klib/kthread.h#L12) | `void kt_forpool_destroy ( void * _fp )` |
| [`seq\kt_forpool_init`](../../third_party/lmx_c99_compact/vendor/klib/kthread.h#L11) | `void * kt_forpool_init ( int n_threads )` |
| [`seq\kt_pipeline`](../../third_party/lmx_c99_compact/vendor/klib/kthread.h#L9) | `void kt_pipeline ( int n_threads , void * ( * func ) ( void * , int , void * ) , void * shared_data , int n_steps )` |

#### `klib/kurl.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\kurl_buflen`](../../third_party/lmx_c99_compact/vendor/klib/kurl.h#L32) | `int kurl_buflen ( kurl_t * ku , int len )` |
| [`seq\kurl_close`](../../third_party/lmx_c99_compact/vendor/klib/kurl.h#L29) | `int kurl_close ( kurl_t * ku )` |
| [`seq\kurl_destroy`](../../third_party/lmx_c99_compact/vendor/klib/kurl.h#L25) | `void kurl_destroy ( void )` |
| [`seq\kurl_dopen`](../../third_party/lmx_c99_compact/vendor/klib/kurl.h#L28) | `kurl_t * kurl_dopen ( int fd )` |
| [`seq\kurl_eof`](../../third_party/lmx_c99_compact/vendor/klib/kurl.h#L35) | `int kurl_eof ( const kurl_t * ku )` |
| [`seq\kurl_error`](../../third_party/lmx_c99_compact/vendor/klib/kurl.h#L37) | `int kurl_error ( const kurl_t * ku )` |
| [`seq\kurl_fileno`](../../third_party/lmx_c99_compact/vendor/klib/kurl.h#L36) | `int kurl_fileno ( const kurl_t * ku )` |
| [`seq\kurl_init`](../../third_party/lmx_c99_compact/vendor/klib/kurl.h#L24) | `int kurl_init ( void )` |
| [`seq\kurl_open`](../../third_party/lmx_c99_compact/vendor/klib/kurl.h#L27) | `kurl_t * kurl_open ( const char * url , kurl_opt_t * opt )` |
| [`seq\kurl_read`](../../third_party/lmx_c99_compact/vendor/klib/kurl.h#L30) | `ssize_t kurl_read ( kurl_t * ku , void * buf , size_t nbytes )` |
| [`seq\kurl_seek`](../../third_party/lmx_c99_compact/vendor/klib/kurl.h#L31) | `off_t kurl_seek ( kurl_t * ku , off_t offset , int whence )` |
| [`seq\kurl_tell`](../../third_party/lmx_c99_compact/vendor/klib/kurl.h#L34) | `off_t kurl_tell ( const kurl_t * ku )` |

#### `klib/lmx/c99_strdup.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\lmx_klib_strdup`](../../third_party/lmx_c99_compact/vendor/klib/lmx/c99_strdup.h#L7) | `static char * lmx_klib_strdup ( const char * s )` |

#### `klib/lmx/kopen.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\kclose`](../../third_party/lmx_c99_compact/vendor/klib/lmx/kopen.h#L8) | `int kclose ( void * handle )` |
| [`seq\kopen`](../../third_party/lmx_c99_compact/vendor/klib/lmx/kopen.h#L7) | `void * kopen ( const char * filename , int * fd )` |

#### `klib/lmx/ksa.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\ksa_bwt`](../../third_party/lmx_c99_compact/vendor/klib/lmx/ksa.h#L10) | `int ksa_bwt ( unsigned char * text , int n , int k )` |
| [`seq\ksa_bwt64`](../../third_party/lmx_c99_compact/vendor/klib/lmx/ksa.h#L12) | `int ksa_bwt64 ( unsigned char * text , int64_t n , int k )` |
| [`seq\ksa_sa`](../../third_party/lmx_c99_compact/vendor/klib/lmx/ksa.h#L9) | `int ksa_sa ( const unsigned char * text , int * suffix_array , int n , int k )` |
| [`seq\ksa_sa64`](../../third_party/lmx_c99_compact/vendor/klib/lmx/ksa.h#L11) | `int ksa_sa64 ( const unsigned char * text , int64_t * suffix_array , int64_t n , int k )` |

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
