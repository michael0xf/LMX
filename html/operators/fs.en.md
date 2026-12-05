# Files and directories

[All operator groups](../operators.en.md)

Group: `fs`.

## Libraries

- [gb](#library-bundles-extra-gb)
- [APR](#library-platform-extra-apr)
- [SDL3](#library-platform-extra-sdl3)
- [fatfs](#library-storage-extra-fatfs)
- [littlefs](#library-storage-extra-littlefs)
- [spiffs](#library-storage-extra-spiffs)

<a id="library-bundles-extra-gb"></a>
## gb

C utilities covering memory, strings, containers and platform services. Use the exact platform profile and each returned allocation owner.

[Library help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`fs\gb_file_close`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2034) | `GB_DEF gbFileError gb_file_close ( gbFile * file )` |
| [`fs\gb_file_copy`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2059) | `GB_DEF b32 gb_file_copy ( char const * existing_filename , char const * new_filename , b32 fail_if_exists )` |
| [`fs\gb_file_create`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2022) | `GB_DEF gbFileError gb_file_create ( gbFile * file , char const * filename )` |
| [`fs\gb_file_exists`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2057) | `GB_DEF b32 gb_file_exists ( char const * filepath )` |
| [`fs\gb_file_free_contents`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2053) | `GB_DEF void gb_file_free_contents ( gbFileContents * fc )` |
| [`fs\gb_file_get_standard`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2020) | `GB_DEF gbFile * const gb_file_get_standard ( gbFileStandardType std )` |
| [`fs\gb_file_has_changed`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2040) | `GB_DEF b32 gb_file_has_changed ( gbFile * file )` |
| [`fs\gb_file_last_write_time`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2058) | `GB_DEF gbFileTime gb_file_last_write_time ( char const * filepath )` |
| [`fs\gb_file_move`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2060) | `GB_DEF b32 gb_file_move ( char const * existing_filename , char const * new_filename )` |
| [`fs\gb_file_name`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2038) | `GB_DEF char const * gb_file_name ( gbFile * file )` |
| [`fs\gb_file_new`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2025) | `GB_DEF gbFileError gb_file_new ( gbFile * file , gbFileDescriptor fd , gbFileOperations ops , char const * filename )` |
| [`fs\gb_file_open`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2023) | `GB_DEF gbFileError gb_file_open ( gbFile * file , char const * filename )` |
| [`fs\gb_file_open_mode`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2024) | `GB_DEF gbFileError gb_file_open_mode ( gbFile * file , gbFileMode mode , char const * filename )` |
| [`fs\gb_file_read`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2035) | `GB_DEF b32 gb_file_read ( gbFile * file , void * buffer , isize size )` |
| [`fs\gb_file_read_at`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2028) | `GB_DEF b32 gb_file_read_at ( gbFile * file , void * buffer , isize size , i64 offset )` |
| [`fs\gb_file_read_at_check`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2026) | `GB_DEF b32 gb_file_read_at_check ( gbFile * file , void * buffer , isize size , i64 offset , isize * bytes_read )` |
| [`fs\gb_file_read_contents`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2052) | `GB_DEF gbFileContents gb_file_read_contents ( gbAllocator a , b32 zero_terminate , char const * filepath )` |
| [`fs\gb_file_remove`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2061) | `GB_DEF b32 gb_file_remove ( char const * filename )` |
| [`fs\gb_file_seek`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2030) | `GB_DEF i64 gb_file_seek ( gbFile * file , i64 offset )` |
| [`fs\gb_file_seek_to_end`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2031) | `GB_DEF i64 gb_file_seek_to_end ( gbFile * file )` |
| [`fs\gb_file_size`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2037) | `GB_DEF i64 gb_file_size ( gbFile * file )` |
| [`fs\gb_file_skip`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2032) | `GB_DEF i64 gb_file_skip ( gbFile * file , i64 bytes )` |
| [`fs\gb_file_tell`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2033) | `GB_DEF i64 gb_file_tell ( gbFile * file )` |
| [`fs\gb_file_truncate`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2039) | `GB_DEF gbFileError gb_file_truncate ( gbFile * file , i64 size )` |
| [`fs\gb_file_write`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2036) | `GB_DEF b32 gb_file_write ( gbFile * file , void const * buffer , isize size )` |
| [`fs\gb_file_write_at`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2029) | `GB_DEF b32 gb_file_write_at ( gbFile * file , void const * buffer , isize size , i64 offset )` |
| [`fs\gb_file_write_at_check`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2027) | `GB_DEF b32 gb_file_write_at_check ( gbFile * file , void const * buffer , isize size , i64 offset , isize * bytes_written )` |

<a id="library-platform-extra-apr"></a>
## APR

Apache Portable Runtime provides pools, collections and operating-system abstractions. Hash tables belong to a pool.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `apr_file_info.h`

| Operation | Reference and C signature |
| --- | --- |
| [`fs\apr_dir_close`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L252) | close the specified directory. `APR_DECLARE ( apr_status_t ) apr_dir_close ( apr_dir_t * thedir )` |
| [`fs\apr_dir_open`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L244) | Open the specified directory. `APR_DECLARE ( apr_status_t ) apr_dir_open ( apr_dir_t * * new_dir , const char * dirname , apr_pool_t * pool )` |
| [`fs\apr_dir_read`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L267) | Read the next entry from the specified directory. `APR_DECLARE ( apr_status_t ) apr_dir_read ( apr_finfo_t * finfo , apr_int32_t wanted , apr_dir_t * thedir )` |
| [`fs\apr_dir_rewind`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L274) | Rewind the directory to the first entry. `APR_DECLARE ( apr_status_t ) apr_dir_rewind ( apr_dir_t * thedir )` |
| [`fs\apr_filepath_encoding`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L419) | Determine the encoding used internally by the FilePath functions `APR_DECLARE ( apr_status_t ) apr_filepath_encoding ( int * style , apr_pool_t * p )` |
| [`fs\apr_filepath_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L393) | `APR_DECLARE ( apr_status_t ) apr_filepath_get ( char * * path , apr_int32_t flags , apr_pool_t * p )` |
| [`fs\apr_filepath_list_merge`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L382) | Merge a list of search path components into a single search path `APR_DECLARE ( apr_status_t ) apr_filepath_list_merge ( char * * liststr , apr_array_header_t * pathelts , apr_pool_t * p )` |
| [`fs\apr_filepath_list_split`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L369) | Split a search path into separate components `APR_DECLARE ( apr_status_t ) apr_filepath_list_split ( apr_array_header_t * * pathelts , const char * liststr , apr_pool_t * p )` |
| [`fs\apr_filepath_merge`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L354) | Merge additional file path onto the previously processed rootpath `APR_DECLARE ( apr_status_t ) apr_filepath_merge ( char * * newpath , const char * rootpath , const char * addpath , apr_int32_t flags , apr_pool_t * p )` |
| [`fs\apr_filepath_root`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L336) | Extract the rootpath from the given filepath `APR_DECLARE ( apr_status_t ) apr_filepath_root ( const char * * rootpath , const char * * filepath , apr_int32_t flags , apr_pool_t * p )` |
| [`fs\apr_filepath_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L401) | Set the default file path (for relative file names) `APR_DECLARE ( apr_status_t ) apr_filepath_set ( const char * path , apr_pool_t * p )` |
| [`fs\apr_stat`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L229) | get the specified file's stats. `APR_DECLARE ( apr_status_t ) apr_stat ( apr_finfo_t * finfo , const char * fname , apr_int32_t wanted , apr_pool_t * pool )` |

#### `apr_file_io.h`

| Operation | Reference and C signature |
| --- | --- |
| [`fs\apr_dir_make`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L901) | Create a new directory on the file system. `APR_DECLARE ( apr_status_t ) apr_dir_make ( const char * path , apr_fileperms_t perm , apr_pool_t * pool )` |
| [`fs\apr_dir_make_recursive`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L911) | Creates a new directory on the file system, but behaves like 'mkdir -p'. `APR_DECLARE ( apr_status_t ) apr_dir_make_recursive ( const char * path , apr_fileperms_t perm , apr_pool_t * pool )` |
| [`fs\apr_dir_remove`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L922) | Remove directory from the file system. `APR_DECLARE ( apr_status_t ) apr_dir_remove ( const char * path , apr_pool_t * pool )` |
| [`fs\apr_file_append`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L323) | Append the specified file to another file. `APR_DECLARE ( apr_status_t ) apr_file_append ( const char * from_path , const char * to_path , apr_fileperms_t perms , apr_pool_t * pool )` |
| [`fs\apr_file_attrs_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L878) | Set attributes of the specified file. `APR_DECLARE ( apr_status_t ) apr_file_attrs_set ( const char * fname , apr_fileattrs_t attributes , apr_fileattrs_t attr_mask , apr_pool_t * pool )` |
| [`fs\apr_file_buffer_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L666) | Give the specified apr file handle a new buffer `APR_DECLARE ( apr_status_t ) apr_file_buffer_set ( apr_file_t * thefile , char * buffer , apr_size_t bufsize )` |
| [`fs\apr_file_buffer_size_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L674) | Get the size of any buffer for the specified apr file handle `APR_DECLARE ( apr_size_t ) apr_file_buffer_size_get ( apr_file_t * thefile )` |
| [`fs\apr_file_close`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L258) | Close the specified file. `APR_DECLARE ( apr_status_t ) apr_file_close ( apr_file_t * file )` |
| [`fs\apr_file_copy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L303) | Copy the specified file to another file. `APR_DECLARE ( apr_status_t ) apr_file_copy ( const char * from_path , const char * to_path , apr_fileperms_t perms , apr_pool_t * pool )` |
| [`fs\apr_file_data_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L822) | `APR_DECLARE ( apr_status_t ) apr_file_data_get ( void * * data , const char * key , apr_file_t * file )` |
| [`fs\apr_file_data_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L832) | Set the data associated with the current file. `APR_DECLARE ( apr_status_t ) apr_file_data_set ( apr_file_t * file , void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) )` |
| [`fs\apr_file_datasync`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L615) | Transfer all file modified data to disk. `APR_DECLARE ( apr_status_t ) apr_file_datasync ( apr_file_t * thefile )` |
| [`fs\apr_file_dup`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L624) | Duplicate the specified file descriptor. `APR_DECLARE ( apr_status_t ) apr_file_dup ( apr_file_t * * new_file , apr_file_t * old_file , apr_pool_t * p )` |
| [`fs\apr_file_dup2`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L636) | Duplicate the specified file descriptor and close the original `APR_DECLARE ( apr_status_t ) apr_file_dup2 ( apr_file_t * new_file , apr_file_t * old_file , apr_pool_t * p )` |
| [`fs\apr_file_eof`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L333) | Are we at the end of the file `APR_DECLARE ( apr_status_t ) apr_file_eof ( apr_file_t * fptr )` |
| [`fs\apr_file_flags_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L948) | Retrieve the flags that were passed into apr\_file\_open() when the file was opened. `APR_DECLARE ( apr_int32_t ) apr_file_flags_get ( apr_file_t * f )` |
| [`fs\apr_file_flush`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L603) | Flush the file's buffer. `APR_DECLARE ( apr_status_t ) apr_file_flush ( apr_file_t * thefile )` |
| [`fs\apr_file_getc`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L572) | Read a character from the specified file. `APR_DECLARE ( apr_status_t ) apr_file_getc ( char * ch , apr_file_t * thefile )` |
| [`fs\apr_file_gets`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L589) | Read a line from the specified file `APR_DECLARE ( apr_status_t ) apr_file_gets ( char * str , int len , apr_file_t * thefile )` |
| [`fs\apr_file_info_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L930) | get the specified file's stats. `APR_DECLARE ( apr_status_t ) apr_file_info_get ( apr_finfo_t * finfo , apr_int32_t wanted , apr_file_t * thefile )` |
| [`fs\apr_file_link`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L288) | Create a hard link to the specified file. `APR_DECLARE ( apr_status_t ) apr_file_link ( const char * from_path , const char * to_path )` |
| [`fs\apr_file_lock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L798) | Establish a lock on the specified, open file. `APR_DECLARE ( apr_status_t ) apr_file_lock ( apr_file_t * thefile , int type )` |
| [`fs\apr_file_mktemp`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L983) | Open a temporary file `APR_DECLARE ( apr_status_t ) apr_file_mktemp ( apr_file_t * * fp , char * templ , apr_int32_t flags , apr_pool_t * p )` |
| [`fs\apr_file_mtime_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L891) | Set the mtime of the specified file. `APR_DECLARE ( apr_status_t ) apr_file_mtime_set ( const char * fname , apr_time_t mtime , apr_pool_t * pool )` |
| [`fs\apr_file_name_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L813) | `APR_DECLARE ( apr_status_t ) apr_file_name_get ( const char * * new_path , apr_file_t * thefile )` |
| [`fs\apr_file_namedpipe_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L766) | Create a named pipe. `APR_DECLARE ( apr_status_t ) apr_file_namedpipe_create ( const char * filename , apr_fileperms_t perm , apr_pool_t * pool )` |
| [`fs\apr_file_open`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L250) | Open the specified file. `APR_DECLARE ( apr_status_t ) apr_file_open ( apr_file_t * * newf , const char * fname , apr_int32_t flag , apr_fileperms_t perm , apr_pool_t * pool )` |
| [`fs\apr_file_open_flags_stderr`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L390) | open standard error as an apr file pointer, with flags. `APR_DECLARE ( apr_status_t ) apr_file_open_flags_stderr ( apr_file_t * * thefile , apr_int32_t flags , apr_pool_t * pool )` |
| [`fs\apr_file_open_flags_stdin`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L432) | open standard input as an apr file pointer, with flags. `APR_DECLARE ( apr_status_t ) apr_file_open_flags_stdin ( apr_file_t * * thefile , apr_int32_t flags , apr_pool_t * pool )` |
| [`fs\apr_file_open_flags_stdout`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L411) | open standard output as an apr file pointer, with flags. `APR_DECLARE ( apr_status_t ) apr_file_open_flags_stdout ( apr_file_t * * thefile , apr_int32_t flags , apr_pool_t * pool )` |
| [`fs\apr_file_open_stderr`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L350) | Open standard error as an apr file pointer. `APR_DECLARE ( apr_status_t ) apr_file_open_stderr ( apr_file_t * * thefile , apr_pool_t * pool )` |
| [`fs\apr_file_open_stdin`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L370) | open standard input as an apr file pointer. `APR_DECLARE ( apr_status_t ) apr_file_open_stdin ( apr_file_t * * thefile , apr_pool_t * pool )` |
| [`fs\apr_file_open_stdout`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L360) | open standard output as an apr file pointer. `APR_DECLARE ( apr_status_t ) apr_file_open_stdout ( apr_file_t * * thefile , apr_pool_t * pool )` |
| [`fs\apr_file_perms_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L859) | set the specified file's permission bits. `APR_DECLARE ( apr_status_t ) apr_file_perms_set ( const char * fname , apr_fileperms_t perms )` |
| [`fs\apr_file_pipe_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L704) | `APR_DECLARE ( apr_status_t ) apr_file_pipe_create ( apr_file_t * * in , apr_file_t * * out , apr_pool_t * pool )` |
| [`fs\apr_file_pipe_create_ex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L728) | Create an anonymous pipe which portably supports async timeout options. `APR_DECLARE ( apr_status_t ) apr_file_pipe_create_ex ( apr_file_t * * in , apr_file_t * * out , apr_int32_t blocking , apr_pool_t * pool )` |
| [`fs\apr_file_pipe_create_pools`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L754) | Create an anonymous pipe which portably supports async timeout options, placing each side of the pipe in a different pool. `APR_DECLARE ( apr_status_t ) apr_file_pipe_create_pools ( apr_file_t * * in , apr_file_t * * out , apr_int32_t blocking , apr_pool_t * pool_in , apr_pool_t * pool_out )` |
| [`fs\apr_file_pipe_timeout_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L775) | Get the timeout value for a pipe or manipulate the blocking state. `APR_DECLARE ( apr_status_t ) apr_file_pipe_timeout_get ( apr_file_t * thepipe , apr_interval_time_t * timeout )` |
| [`fs\apr_file_pipe_timeout_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L784) | Set the timeout value for a pipe or manipulate the blocking state. `APR_DECLARE ( apr_status_t ) apr_file_pipe_timeout_set ( apr_file_t * thepipe , apr_interval_time_t timeout )` |
| [`fs\apr_file_printf`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L843) | Write a string to a file using a printf format. `APR_DECLARE_NONSTD ( int ) apr_file_printf ( apr_file_t * fptr , const char * format , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )` |
| [`fs\apr_file_putc`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L565) | Write a character into the specified file. `APR_DECLARE ( apr_status_t ) apr_file_putc ( char ch , apr_file_t * thefile )` |
| [`fs\apr_file_puts`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L597) | Write the string into the specified file. `APR_DECLARE ( apr_status_t ) apr_file_puts ( const char * str , apr_file_t * thefile )` |
| [`fs\apr_file_read`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L453) | Read data from the specified file. `APR_DECLARE ( apr_status_t ) apr_file_read ( apr_file_t * thefile , void * buf , apr_size_t * nbytes )` |
| [`fs\apr_file_read_full`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L513) | Read data from the specified file, ensuring that the buffer is filled before returning. `APR_DECLARE ( apr_status_t ) apr_file_read_full ( apr_file_t * thefile , void * buf , apr_size_t nbytes , apr_size_t * bytes_read )` |
| [`fs\apr_file_remove`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L267) | Delete the specified file. `APR_DECLARE ( apr_status_t ) apr_file_remove ( const char * path , apr_pool_t * pool )` |
| [`fs\apr_file_rename`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L278) | Rename the specified file. `APR_DECLARE ( apr_status_t ) apr_file_rename ( const char * from_path , const char * to_path , apr_pool_t * pool )` |
| [`fs\apr_file_seek`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L687) | Move the read/write file offset to a specified byte within a file. `APR_DECLARE ( apr_status_t ) apr_file_seek ( apr_file_t * thefile , apr_seek_where_t where , apr_off_t * offset )` |
| [`fs\apr_file_setaside`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L651) | Move the specified file descriptor to a new pool `APR_DECLARE ( apr_status_t ) apr_file_setaside ( apr_file_t * * new_file , apr_file_t * old_file , apr_pool_t * p )` |
| [`fs\apr_file_sync`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L609) | Transfer all file modified data and metadata to disk. `APR_DECLARE ( apr_status_t ) apr_file_sync ( apr_file_t * thefile )` |
| [`fs\apr_file_trunc`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L941) | Truncate the file's length to the specified offset `APR_DECLARE ( apr_status_t ) apr_file_trunc ( apr_file_t * fp , apr_off_t offset )` |
| [`fs\apr_file_ungetc`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L579) | Put a character back onto a specified stream. `APR_DECLARE ( apr_status_t ) apr_file_ungetc ( char ch , apr_file_t * thefile )` |
| [`fs\apr_file_unlock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L804) | Remove any outstanding locks on the file. `APR_DECLARE ( apr_status_t ) apr_file_unlock ( apr_file_t * thefile )` |
| [`fs\apr_file_write`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L471) | Write data to the specified file. `APR_DECLARE ( apr_status_t ) apr_file_write ( apr_file_t * thefile , const void * buf , apr_size_t * nbytes )` |
| [`fs\apr_file_write_full`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L537) | Write data to the specified file, ensuring that all of the data is written before returning. `APR_DECLARE ( apr_status_t ) apr_file_write_full ( apr_file_t * thefile , const void * buf , apr_size_t nbytes , apr_size_t * bytes_written )` |
| [`fs\apr_file_writev`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L489) | Write data from iovec array to the specified file. `APR_DECLARE ( apr_status_t ) apr_file_writev ( apr_file_t * thefile , const struct iovec * vec , apr_size_t nvec , apr_size_t * nbytes )` |
| [`fs\apr_file_writev_full`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L556) | Write data from iovec array to the specified file, ensuring that all of the data is written before returning. `APR_DECLARE ( apr_status_t ) apr_file_writev_full ( apr_file_t * thefile , const struct iovec * vec , apr_size_t nvec , apr_size_t * nbytes )` |
| [`fs\apr_temp_dir_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L996) | Find an existing directory suitable as a temporary storage location. `APR_DECLARE ( apr_status_t ) apr_temp_dir_get ( const char * * temp_dir , apr_pool_t * p )` |

<a id="library-platform-extra-sdl3"></a>
## SDL3

SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities.

[Library help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `SDL3/SDL_filesystem.h`

| Operation | Reference and C signature |
| --- | --- |
| [`fs\SDL_CopyFile`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L454) | `extern SDL_DECLSPEC bool SDLCALL SDL_CopyFile ( const char * oldpath , const char * newpath )` |
| [`fs\SDL_CreateDirectory`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L304) | Create a directory, and any missing parent directories. `extern SDL_DECLSPEC bool SDLCALL SDL_CreateDirectory ( const char * path )` |
| [`fs\SDL_EnumerateDirectory`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L369) | Enumerate a directory through a callback function. `extern SDL_DECLSPEC bool SDLCALL SDL_EnumerateDirectory ( const char * path , SDL_EnumerateDirectoryCallback callback , void * userdata )` |
| [`fs\SDL_GetBasePath`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L101) | Get the directory where the application was run from. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetBasePath ( void )` |
| [`fs\SDL_GetCurrentDirectory`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L529) | Get what the system believes is the "current working directory." `extern SDL_DECLSPEC char * SDLCALL SDL_GetCurrentDirectory ( void )` |
| [`fs\SDL_GetPathInfo`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L473) | Get information about a filesystem path. `extern SDL_DECLSPEC bool SDLCALL SDL_GetPathInfo ( const char * path , SDL_PathInfo * info )` |
| [`fs\SDL_GetPrefPath`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L164) | Get the user-and-app-specific path where files can be written. `extern SDL_DECLSPEC char * SDLCALL SDL_GetPrefPath ( const char * org , const char * app )` |
| [`fs\SDL_GetUserFolder`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L236) | Finds the most suitable user folder for a specific purpose. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetUserFolder ( SDL_Folder folder )` |
| [`fs\SDL_GlobDirectory`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L506) | Enumerate a directory tree, filtered by pattern, and return a list. `extern SDL_DECLSPEC char * * SDLCALL SDL_GlobDirectory ( const char * path , const char * pattern , SDL_GlobFlags flags , int * count )` |
| [`fs\SDL_RemovePath`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L385) | Remove a file or an empty directory. `extern SDL_DECLSPEC bool SDLCALL SDL_RemovePath ( const char * path )` |
| [`fs\SDL_RenamePath`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L410) | Rename a file or directory. `extern SDL_DECLSPEC bool SDLCALL SDL_RenamePath ( const char * oldpath , const char * newpath )` |

#### `SDL3/SDL_storage.h`

| Operation | Reference and C signature |
| --- | --- |
| [`fs\SDL_CloseStorage`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L450) | Closes and frees a storage container. `extern SDL_DECLSPEC bool SDLCALL SDL_CloseStorage ( SDL_Storage * storage )` |
| [`fs\SDL_CopyStorageFile`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L609) | Copy a file in a writable storage container. `extern SDL_DECLSPEC bool SDLCALL SDL_CopyStorageFile ( SDL_Storage * storage , const char * oldpath , const char * newpath )` |
| [`fs\SDL_CreateStorageDirectory`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L536) | Create a directory in a writable storage container. `extern SDL_DECLSPEC bool SDLCALL SDL_CreateStorageDirectory ( SDL_Storage * storage , const char * path )` |
| [`fs\SDL_EnumerateStorageDirectory`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L565) | Enumerate a directory in a storage container through a callback function. `extern SDL_DECLSPEC bool SDLCALL SDL_EnumerateStorageDirectory ( SDL_Storage * storage , const char * path , SDL_EnumerateDirectoryCallback callback , void * userdata )` |
| [`fs\SDL_GetStorageFileSize`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L481) | Query the size of a file within a storage container. `extern SDL_DECLSPEC bool SDLCALL SDL_GetStorageFileSize ( SDL_Storage * storage , const char * path , Uint64 * length )` |
| [`fs\SDL_GetStoragePathInfo`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L625) | Get information about a filesystem path in a storage container. `extern SDL_DECLSPEC bool SDLCALL SDL_GetStoragePathInfo ( SDL_Storage * storage , const char * path , SDL_PathInfo * info )` |
| [`fs\SDL_GetStorageSpaceRemaining`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L638) | Queries the remaining space in a storage container. `extern SDL_DECLSPEC Uint64 SDLCALL SDL_GetStorageSpaceRemaining ( SDL_Storage * storage )` |
| [`fs\SDL_GlobStorageDirectory`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L678) | Enumerate a directory tree, filtered by pattern, and return a list. `extern SDL_DECLSPEC char * * SDLCALL SDL_GlobStorageDirectory ( SDL_Storage * storage , const char * path , const char * pattern , SDL_GlobFlags flags , int * count )` |
| [`fs\SDL_OpenFileStorage`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L403) | Opens up a container for local filesystem storage. `extern SDL_DECLSPEC SDL_Storage * SDLCALL SDL_OpenFileStorage ( const char * path )` |
| [`fs\SDL_OpenStorage`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L432) | Opens up a container using a client-provided storage interface. `extern SDL_DECLSPEC SDL_Storage * SDLCALL SDL_OpenStorage ( const SDL_StorageInterface * iface , void * userdata )` |
| [`fs\SDL_OpenTitleStorage`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L353) | Opens up a read-only container for the application's filesystem. `extern SDL_DECLSPEC SDL_Storage * SDLCALL SDL_OpenTitleStorage ( const char * override , SDL_PropertiesID props )` |
| [`fs\SDL_OpenUserStorage`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L379) | Opens up a container for a user's unique read/write filesystem. `extern SDL_DECLSPEC SDL_Storage * SDLCALL SDL_OpenUserStorage ( const char * org , const char * app , SDL_PropertiesID props )` |
| [`fs\SDL_ReadStorageFile`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L504) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadStorageFile ( SDL_Storage * storage , const char * path , void * destination , Uint64 length )` |
| [`fs\SDL_RemoveStoragePath`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L579) | Remove a file or an empty directory in a writable storage container. `extern SDL_DECLSPEC bool SDLCALL SDL_RemoveStoragePath ( SDL_Storage * storage , const char * path )` |
| [`fs\SDL_RenameStoragePath`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L594) | Rename a file or directory in a writable storage container. `extern SDL_DECLSPEC bool SDLCALL SDL_RenameStoragePath ( SDL_Storage * storage , const char * oldpath , const char * newpath )` |
| [`fs\SDL_StorageReady`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L465) | Checks if the storage container is ready to use. `extern SDL_DECLSPEC bool SDLCALL SDL_StorageReady ( SDL_Storage * storage )` |
| [`fs\SDL_WriteStorageFile`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L522) | Synchronously write a file from client memory into a storage container. `extern SDL_DECLSPEC bool SDLCALL SDL_WriteStorageFile ( SDL_Storage * storage , const char * path , const void * source , Uint64 length )` |

<a id="library-storage-extra-fatfs"></a>
## fatfs

FAT filesystem implementation over an application-supplied block-device interface. File and buffer layouts depend on ffconf.h.

[Library help](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3) · [Operation catalog](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx)

### Example

Read a three-byte file LMX using a four-byte destination, checking FR_OK and the three-byte output count.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_fatfs\capi_59fbb6e1ff4223b9(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_fp` | A valid open FIL at offset zero for a fixture-owned read-only file containing exactly the bytes LMX. |
| `arg_buff` | An admitted writable four-byte destination buffer. |
| `arg_btr` | `4` — Requested maximum byte count. |
| `arg_br` | A writable native UINT output slot for the byte count. |

Conditions of this example:

- Use a RAM-backed or isolated test volume with the retained ffconf.h and matching diskio implementation; no real filesystem is reformatted.
- Check mount and file-open results before admitting this request.
- The fixture owns the mounted volume and FIL. Keep the file open through the call, then close and unmount via FatFs.

The example check expects: `0`.

[Example, result check and source references](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `fatfs/source/diskio.h`

| Operation | Reference and C signature |
| --- | --- |
| [`fs\disk_initialize`](../../third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L29) | `DSTATUS disk_initialize ( BYTE pdrv )` |
| [`fs\disk_ioctl`](../../third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L33) | `DRESULT disk_ioctl ( BYTE pdrv , BYTE cmd , void * buff )` |
| [`fs\disk_read`](../../third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L31) | `DRESULT disk_read ( BYTE pdrv , BYTE * buff , LBA_t sector , UINT count )` |
| [`fs\disk_status`](../../third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L30) | `DSTATUS disk_status ( BYTE pdrv )` |
| [`fs\disk_write`](../../third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L32) | `DRESULT disk_write ( BYTE pdrv , const BYTE * buff , LBA_t sector , UINT count )` |

#### `fatfs/source/ff.h`

| Operation | Reference and C signature |
| --- | --- |
| [`fs\f_chdir`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L341) | `FRESULT f_chdir ( const TCHAR * path )` |
| [`fs\f_chdrive`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L342) | `FRESULT f_chdrive ( const TCHAR * path )` |
| [`fs\f_chmod`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L339) | `FRESULT f_chmod ( const TCHAR * path , BYTE attr , BYTE mask )` |
| [`fs\f_close`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L324) | `FRESULT f_close ( FIL * fp )` |
| [`fs\f_closedir`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L331) | `FRESULT f_closedir ( DIR * dp )` |
| [`fs\f_expand`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L348) | `FRESULT f_expand ( FIL * fp , FSIZE_t fsz , BYTE opt )` |
| [`fs\f_fdisk`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L351) | `FRESULT f_fdisk ( BYTE pdrv , const LBA_t ptbl [ ] , void * work )` |
| [`fs\f_findfirst`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L333) | `FRESULT f_findfirst ( DIR * dp , FILINFO * fno , const TCHAR * path , const TCHAR * pattern )` |
| [`fs\f_findnext`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L334) | `FRESULT f_findnext ( DIR * dp , FILINFO * fno )` |
| [`fs\f_forward`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L347) | `FRESULT f_forward ( FIL * fp , UINT ( * func ) ( const BYTE * , UINT ) , UINT btf , UINT * bf )` |
| [`fs\f_getcwd`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L343) | `FRESULT f_getcwd ( TCHAR * buff , UINT len )` |
| [`fs\f_getfree`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L344) | `FRESULT f_getfree ( const TCHAR * path , DWORD * nclst , FATFS * * fatfs )` |
| [`fs\f_getlabel`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L345) | `FRESULT f_getlabel ( const TCHAR * path , TCHAR * label , DWORD * vsn )` |
| [`fs\f_gets`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L356) | `TCHAR * f_gets ( TCHAR * buff , int len , FIL * fp )` |
| [`fs\f_lseek`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L327) | `FRESULT f_lseek ( FIL * fp , FSIZE_t ofs )` |
| [`fs\f_mkdir`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L335) | `FRESULT f_mkdir ( const TCHAR * path )` |
| [`fs\f_mkfs`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L350) | `FRESULT f_mkfs ( const TCHAR * path , const MKFS_PARM * opt , void * work , UINT len )` |
| [`fs\f_mount`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L349) | `FRESULT f_mount ( FATFS * fs , const TCHAR * path , BYTE opt )` |
| [`fs\f_open`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L323) | `FRESULT f_open ( FIL * fp , const TCHAR * path , BYTE mode )` |
| [`fs\f_opendir`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L330) | `FRESULT f_opendir ( DIR * dp , const TCHAR * path )` |
| [`fs\f_printf`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L355) | `int f_printf ( FIL * fp , const TCHAR * str , ... )` |
| [`fs\f_putc`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L353) | `int f_putc ( TCHAR c , FIL * fp )` |
| [`fs\f_puts`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L354) | `int f_puts ( const TCHAR * str , FIL * cp )` |
| [`fs\f_read`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L325) | `FRESULT f_read ( FIL * fp , void * buff , UINT btr , UINT * br )` |
| [`fs\f_readdir`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L332) | `FRESULT f_readdir ( DIR * dp , FILINFO * fno )` |
| [`fs\f_rename`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L337) | `FRESULT f_rename ( const TCHAR * path_old , const TCHAR * path_new )` |
| [`fs\f_setcp`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L352) | `FRESULT f_setcp ( WORD cp )` |
| [`fs\f_setlabel`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L346) | `FRESULT f_setlabel ( const TCHAR * label )` |
| [`fs\f_stat`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L338) | `FRESULT f_stat ( const TCHAR * path , FILINFO * fno )` |
| [`fs\f_sync`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L329) | `FRESULT f_sync ( FIL * fp )` |
| [`fs\f_truncate`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L328) | `FRESULT f_truncate ( FIL * fp )` |
| [`fs\f_unlink`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L336) | `FRESULT f_unlink ( const TCHAR * path )` |
| [`fs\f_utime`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L340) | `FRESULT f_utime ( const TCHAR * path , const FILINFO * fno )` |
| [`fs\f_write`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L326) | `FRESULT f_write ( FIL * fp , const void * buff , UINT btw , UINT * bw )` |
| [`fs\ff_memalloc`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L394) | `void * ff_memalloc ( UINT msize )` |
| [`fs\ff_memfree`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L395) | `void ff_memfree ( void * mblock )` |
| [`fs\ff_mutex_create`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L398) | `int ff_mutex_create ( int vol )` |
| [`fs\ff_mutex_delete`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L399) | `void ff_mutex_delete ( int vol )` |
| [`fs\ff_mutex_give`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L401) | `void ff_mutex_give ( int vol )` |
| [`fs\ff_mutex_take`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L400) | `int ff_mutex_take ( int vol )` |
| [`fs\ff_oem2uni`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L385) | `WCHAR ff_oem2uni ( WCHAR oem , WORD cp )` |
| [`fs\ff_uni2oem`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L386) | `WCHAR ff_uni2oem ( DWORD uni , WORD cp )` |
| [`fs\ff_wtoupper`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L387) | `DWORD ff_wtoupper ( DWORD uni )` |
| [`fs\get_fattime`](../../third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L378) | `DWORD get_fattime ( void )` |

<a id="library-storage-extra-littlefs"></a>
## littlefs

A small power-loss-resilient filesystem whose metadata uses an incremental CRC helper.

[Library help](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3) · [Operation catalog](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx)

### Example

Update a CRC initialized to 0xffffffff with ASCII 123456789; retain the uncomplemented accumulator.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_littlefs\capi_f288d7d026fe4d39(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_crc` | `4294967295` — Initial unsigned 32-bit CRC state. |
| `arg_buffer` | A readable contiguous buffer containing the nine ASCII digits 123456789. |
| `arg_size` | `9` — Number of input bytes. |

Conditions of this example:

- Use the retained default lfs\_crc implementation, or an admitted LFS\_CRC override that satisfies the same contract.
- The input buffer is read-only and is not retained. This calculation performs no filesystem I/O.

The example check expects: `873187033`.

[Example, result check and source references](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `littlefs/lfs.h`

| Operation | Reference and C signature |
| --- | --- |
| [`fs\lfs_dir_close`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L680) | `int lfs_dir_close ( lfs_t * lfs , lfs_dir_t * dir )` |
| [`fs\lfs_dir_open`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L674) | `int lfs_dir_open ( lfs_t * lfs , lfs_dir_t * dir , const char * path )` |
| [`fs\lfs_dir_read`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L687) | `int lfs_dir_read ( lfs_t * lfs , lfs_dir_t * dir , struct lfs_info * info )` |
| [`fs\lfs_dir_rewind`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L708) | `int lfs_dir_rewind ( lfs_t * lfs , lfs_dir_t * dir )` |
| [`fs\lfs_dir_seek`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L695) | `int lfs_dir_seek ( lfs_t * lfs , lfs_dir_t * dir , lfs_off_t off )` |
| [`fs\lfs_dir_tell`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L703) | `lfs_soff_t lfs_dir_tell ( lfs_t * lfs , lfs_dir_t * dir )` |
| [`fs\lfs_file_close`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L602) | `int lfs_file_close ( lfs_t * lfs , lfs_file_t * file )` |
| [`fs\lfs_file_open`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L575) | `int lfs_file_open ( lfs_t * lfs , lfs_file_t * file , const char * path , int flags )` |
| [`fs\lfs_file_opencfg`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L592) | `int lfs_file_opencfg ( lfs_t * lfs , lfs_file_t * file , const char * path , int flags , const struct lfs_file_config * config )` |
| [`fs\lfs_file_read`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L614) | `lfs_ssize_t lfs_file_read ( lfs_t * lfs , lfs_file_t * file , void * buffer , lfs_size_t size )` |
| [`fs\lfs_file_rewind`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L652) | `int lfs_file_rewind ( lfs_t * lfs , lfs_file_t * file )` |
| [`fs\lfs_file_seek`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L632) | `lfs_soff_t lfs_file_seek ( lfs_t * lfs , lfs_file_t * file , lfs_soff_t off , int whence )` |
| [`fs\lfs_file_size`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L658) | `lfs_soff_t lfs_file_size ( lfs_t * lfs , lfs_file_t * file )` |
| [`fs\lfs_file_sync`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L608) | `int lfs_file_sync ( lfs_t * lfs , lfs_file_t * file )` |
| [`fs\lfs_file_tell`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L646) | `lfs_soff_t lfs_file_tell ( lfs_t * lfs , lfs_file_t * file )` |
| [`fs\lfs_file_truncate`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L639) | `int lfs_file_truncate ( lfs_t * lfs , lfs_file_t * file , lfs_off_t size )` |
| [`fs\lfs_file_write`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L624) | `lfs_ssize_t lfs_file_write ( lfs_t * lfs , lfs_file_t * file , const void * buffer , lfs_size_t size )` |
| [`fs\lfs_format`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L484) | `int lfs_format ( lfs_t * lfs , const struct lfs_config * config )` |
| [`fs\lfs_fs_gc`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L763) | `int lfs_fs_gc ( lfs_t * lfs )` |
| [`fs\lfs_fs_grow`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L777) | `int lfs_fs_grow ( lfs_t * lfs , lfs_size_t block_count )` |
| [`fs\lfs_fs_mkconsistent`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L745) | `int lfs_fs_mkconsistent ( lfs_t * lfs )` |
| [`fs\lfs_fs_size`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L725) | `lfs_ssize_t lfs_fs_size ( lfs_t * lfs )` |
| [`fs\lfs_fs_stat`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L717) | `int lfs_fs_stat ( lfs_t * lfs , struct lfs_fsinfo * fsinfo )` |
| [`fs\lfs_fs_traverse`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L734) | `int lfs_fs_traverse ( lfs_t * lfs , int ( * cb ) ( void * , lfs_block_t ) , void * data )` |
| [`fs\lfs_getattr`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L541) | `lfs_ssize_t lfs_getattr ( lfs_t * lfs , const char * path , uint8_t type , void * buffer , lfs_size_t size )` |
| [`fs\lfs_migrate`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L793) | `int lfs_migrate ( lfs_t * lfs , const struct lfs_config * cfg )` |
| [`fs\lfs_mkdir`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L667) | `int lfs_mkdir ( lfs_t * lfs , const char * path )` |
| [`fs\lfs_mount`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L495) | `int lfs_mount ( lfs_t * lfs , const struct lfs_config * config )` |
| [`fs\lfs_remove`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L510) | `int lfs_remove ( lfs_t * lfs , const char * path )` |
| [`fs\lfs_removeattr`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L562) | `int lfs_removeattr ( lfs_t * lfs , const char * path , uint8_t type )` |
| [`fs\lfs_rename`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L520) | `int lfs_rename ( lfs_t * lfs , const char * oldpath , const char * newpath )` |
| [`fs\lfs_setattr`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L552) | `int lfs_setattr ( lfs_t * lfs , const char * path , uint8_t type , const void * buffer , lfs_size_t size )` |
| [`fs\lfs_stat`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L527) | `int lfs_stat ( lfs_t * lfs , const char * path , struct lfs_info * info )` |
| [`fs\lfs_unmount`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L501) | `int lfs_unmount ( lfs_t * lfs )` |

#### `littlefs/lfs_util.h`

| Operation | Reference and C signature |
| --- | --- |
| [`fs\lfs_aligndown`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L135) | `static inline uint32_t lfs_aligndown ( uint32_t a , uint32_t alignment )` |
| [`fs\lfs_alignup`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L139) | `static inline uint32_t lfs_alignup ( uint32_t a , uint32_t alignment )` |
| [`fs\lfs_crc`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L238) | `uint32_t lfs_crc ( uint32_t crc , const void * buffer , size_t size )` |
| [`fs\lfs_ctz`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L161) | `static inline uint32_t lfs_ctz ( uint32_t a )` |
| [`fs\lfs_free`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L257) | `static inline void lfs_free ( void * p )` |
| [`fs\lfs_frombe32`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L210) | `static inline uint32_t lfs_frombe32 ( uint32_t a )` |
| [`fs\lfs_fromle32`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L187) | `static inline uint32_t lfs_fromle32 ( uint32_t a )` |
| [`fs\lfs_malloc`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L245) | `static inline void * lfs_malloc ( size_t size )` |
| [`fs\lfs_max`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L126) | `static inline uint32_t lfs_max ( uint32_t a , uint32_t b )` |
| [`fs\lfs_min`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L130) | `static inline uint32_t lfs_min ( uint32_t a , uint32_t b )` |
| [`fs\lfs_npw2`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L144) | `static inline uint32_t lfs_npw2 ( uint32_t a )` |
| [`fs\lfs_popc`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L170) | `static inline uint32_t lfs_popc ( uint32_t a )` |
| [`fs\lfs_scmp`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L182) | `static inline int lfs_scmp ( uint32_t a , uint32_t b )` |
| [`fs\lfs_tobe32`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L228) | `static inline uint32_t lfs_tobe32 ( uint32_t a )` |
| [`fs\lfs_tole32`](../../third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L205) | `static inline uint32_t lfs_tole32 ( uint32_t a )` |

<a id="library-storage-extra-spiffs"></a>
## spiffs

A small flash filesystem with application-owned flash callbacks and file descriptors.

[Library help](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3) · [Operation catalog](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx)

### Example

Read a fixture file containing the three bytes LMX and obtain a native byte count of 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_spiffs\capi_5066c634cb8c45e1(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_fs` | A successfully mounted fixture-owned SPIFFS instance backed by test RAM. |
| `arg_fh` | A valid readable descriptor positioned at the start of a file whose exact content is LMX. |
| `arg_buf` | An admitted writable three-byte buffer. |
| `arg_len` | `3` — Maximum read length. |

Conditions of this example:

- Use the pinned spiffs\_config.h, matching typedef widths, and read/write/erase callbacks over a test memory region.
- The fixture verifies mount, file creation and reopen results before admitting the read; callbacks complete synchronously.
- The fixture owns the filesystem state, working buffers and descriptor. Close the descriptor before unmounting; no real flash device is altered.

The example check expects: `3`.

[Example, result check and source references](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`fs\SPIFFS_buffer_bytes_for_cache`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L815) | `u32_t SPIFFS_buffer_bytes_for_cache ( spiffs * fs , u32_t num_pages )` |
| [`fs\SPIFFS_buffer_bytes_for_filedescs`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L808) | `u32_t SPIFFS_buffer_bytes_for_filedescs ( spiffs * fs , u32_t num_descs )` |
| [`fs\SPIFFS_bytes_to_ix_map_entries`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L779) | Utility function to get number of spiffs\_page\_ix entries a map buffer must contain on order to map given amount of file data in bytes. `s32_t SPIFFS_bytes_to_ix_map_entries ( spiffs * fs , u32_t bytes )` |
| [`fs\SPIFFS_check`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L605) | Runs a consistency check on given filesystem. `s32_t SPIFFS_check ( spiffs * fs )` |
| [`fs\SPIFFS_clearerr`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L574) | `void SPIFFS_clearerr ( spiffs * fs )` |
| [`fs\SPIFFS_close`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L536) | `s32_t SPIFFS_close ( spiffs * fs , spiffs_file fh )` |
| [`fs\SPIFFS_closedir`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L591) | Closes a directory stream `s32_t SPIFFS_closedir ( spiffs_DIR * d )` |
| [`fs\SPIFFS_creat`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L409) | Creates a new file. `s32_t SPIFFS_creat ( spiffs * fs , const char * path , spiffs_mode mode )` |
| [`fs\SPIFFS_eof`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L691) | Check if EOF reached. `s32_t SPIFFS_eof ( spiffs * fs , spiffs_file fh )` |
| [`fs\SPIFFS_errno`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L568) | `s32_t SPIFFS_errno ( spiffs * fs )` |
| [`fs\SPIFFS_fflush`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L529) | Flushes all pending write operations from cache for given file `s32_t SPIFFS_fflush ( spiffs * fs , spiffs_file fh )` |
| [`fs\SPIFFS_format`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L634) | Formats the entire file system. `s32_t SPIFFS_format ( spiffs * fs )` |
| [`fs\SPIFFS_fremove`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L497) | Removes a file by filehandle `s32_t SPIFFS_fremove ( spiffs * fs , spiffs_file fh )` |
| [`fs\SPIFFS_fstat`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L522) | Gets file status by filehandle `s32_t SPIFFS_fstat ( spiffs * fs , spiffs_file fh , spiffs_stat * s )` |
| [`fs\SPIFFS_ftruncate`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L506) | Truncates a file at given size `s32_t SPIFFS_ftruncate ( spiffs * fs , spiffs_file fh , u32_t new_size )` |
| [`fs\SPIFFS_fupdate_meta`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L561) | Updates file's metadata `s32_t SPIFFS_fupdate_meta ( spiffs * fs , spiffs_file fh , const void * meta )` |
| [`fs\SPIFFS_gc`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L684) | Will try to make room for given amount of bytes in the filesystem by moving pages and erasing blocks. `s32_t SPIFFS_gc ( spiffs * fs , u32_t size )` |
| [`fs\SPIFFS_gc_quick`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L665) | Tries to find a block where most or all pages are deleted, and erase that block if found. `s32_t SPIFFS_gc_quick ( spiffs * fs , u16_t max_free_pages )` |
| [`fs\SPIFFS_info`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L619) | `s32_t SPIFFS_info ( spiffs * fs , u32_t * total , u32_t * used )` |
| [`fs\SPIFFS_ix_map`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L745) | Maps the first level index lookup to a given memory map. `s32_t SPIFFS_ix_map ( spiffs * fs , spiffs_file fh , spiffs_ix_map * map , u32_t offset , u32_t len , spiffs_page_ix * map_buf )` |
| [`fs\SPIFFS_ix_map_entries_to_bytes`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L790) | Utility function to amount of file data bytes that can be mapped when mapping a file with buffer having given number of spiffs\_page\_ix entries. `s32_t SPIFFS_ix_map_entries_to_bytes ( spiffs * fs , u32_t map_page_ix_entries )` |
| [`fs\SPIFFS_ix_remap`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L768) | Moves the offset for the index map given in function SPIFFS\_ix\_map. `s32_t SPIFFS_ix_remap ( spiffs * fs , spiffs_file fh , u32_t offs )` |
| [`fs\SPIFFS_ix_unmap`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L759) | Unmaps the index lookup from this filehandle. `s32_t SPIFFS_ix_unmap ( spiffs * fs , spiffs_file fh )` |
| [`fs\SPIFFS_lseek`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L483) | Moves the read/write file offset. `s32_t SPIFFS_lseek ( spiffs * fs , spiffs_file fh , s32_t offs , int whence )` |
| [`fs\SPIFFS_mount`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L391) | Initializes the file system dynamic parameters and mounts the filesystem. `s32_t SPIFFS_mount ( spiffs * fs , spiffs_config * config , u8_t * work , u8_t * fd_space , u32_t fd_space_size , void * cache , u32_t cache_size , spiffs_check_callback check_cb_f )` |
| [`fs\SPIFFS_mounted`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L640) | `u8_t SPIFFS_mounted ( spiffs * fs )` |
| [`fs\SPIFFS_open`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L420) | Opens/creates a file. `spiffs_file SPIFFS_open ( spiffs * fs , const char * path , spiffs_flags flags , spiffs_mode mode )` |
| [`fs\SPIFFS_open_by_dirent`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L435) | Opens a file by given dir entry. `spiffs_file SPIFFS_open_by_dirent ( spiffs * fs , struct spiffs_dirent * e , spiffs_flags flags , spiffs_mode mode )` |
| [`fs\SPIFFS_open_by_page`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L451) | Opens a file by given page index. `spiffs_file SPIFFS_open_by_page ( spiffs * fs , spiffs_page_ix page_ix , spiffs_flags flags , spiffs_mode mode )` |
| [`fs\SPIFFS_opendir`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L585) | Opens a directory stream corresponding to the given name. `spiffs_DIR * SPIFFS_opendir ( spiffs * fs , const char * name , spiffs_DIR * d )` |
| [`fs\SPIFFS_probe_fs`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L373) | `s32_t SPIFFS_probe_fs ( spiffs_config * config )` |
| [`fs\SPIFFS_read`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L461) | Reads from given filehandle. `s32_t SPIFFS_read ( spiffs * fs , spiffs_file fh , void * buf , s32_t len )` |
| [`fs\SPIFFS_readdir`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L599) | Reads a directory into given spifs\_dirent struct. `struct spiffs_dirent * SPIFFS_readdir ( spiffs_DIR * d , struct spiffs_dirent * e )` |
| [`fs\SPIFFS_remove`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L490) | Removes a file by path `s32_t SPIFFS_remove ( spiffs * fs , const char * path )` |
| [`fs\SPIFFS_rename`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L544) | `s32_t SPIFFS_rename ( spiffs * fs , const char * old , const char * newPath )` |
| [`fs\SPIFFS_set_file_callback_func`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L714) | Registers a callback function that keeps track on operations on file headers. `s32_t SPIFFS_set_file_callback_func ( spiffs * fs , spiffs_file_callback cb_func )` |
| [`fs\SPIFFS_stat`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L514) | Gets file status by path `s32_t SPIFFS_stat ( spiffs * fs , const char * path , spiffs_stat * s )` |
| [`fs\SPIFFS_tell`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L698) | Get position in file. `s32_t SPIFFS_tell ( spiffs * fs , spiffs_file fh )` |
| [`fs\SPIFFS_unmount`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L401) | Unmounts the file system. `void SPIFFS_unmount ( spiffs * fs )` |
| [`fs\SPIFFS_update_meta`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L553) | Updates file's metadata `s32_t SPIFFS_update_meta ( spiffs * fs , const char * name , const void * meta )` |
| [`fs\SPIFFS_vis`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L800) | Prints out a visualization of the filesystem. `s32_t SPIFFS_vis ( spiffs * fs )` |
| [`fs\SPIFFS_write`](../../third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L471) | Writes to given filehandle. `s32_t SPIFFS_write ( spiffs * fs , spiffs_file fh , void * buf , s32_t len )` |

[All operator groups](../operators.en.md)
