# zlib

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Группа: `archive`.

<a id="library-base-zlib"></a>
## zlib

Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. Размеры выходных буферов вызывающего должны учитывать документированные границы и итоговый объём данных.

[Справка библиотеки](../../docs/core_catalog/bindings/base_zlib.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_zlib.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_zlib.lmx)

### Пример

Вычисление гарантированно достаточной выходной ёмкости для 100 исходных байтов.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_zlib\capi_c96172ff21b7735e(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `sourceLen` | `100` — The source length in bytes. |

В проверке примера ожидается: `113`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_zlib.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\adler32_combine`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2030) | `ZEXTERN uLong ZEXPORT adler32_combine ( uLong , uLong , z_off_t )` |
| [`archive\adler32_combine64`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1993) | `ZEXTERN uLong ZEXPORT adler32_combine64 ( uLong , uLong , z_off64_t )` |
| [`archive\adler32_z`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1839) | Same as adler32(), but with a size\_t length. `ZEXTERN uLong ZEXPORT adler32_z ( uLong adler , const Bytef * buf , z_size_t len )` |
| [`archive\compress2_z`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1295) | Compresses the source buffer into the destination buffer. `ZEXTERN int ZEXPORT compress2_z ( Bytef * dest , z_size_t * destLen , const Bytef * source , z_size_t sourceLen , int level )` |
| [`archive\compressBound_z`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1312) | compressBound() returns an upper bound on the compressed size after compress() or compress2() on sourceLen bytes. `ZEXTERN z_size_t ZEXPORT compressBound_z ( z_size_t sourceLen )` |
| [`archive\compress_z`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1277) | Compresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer. `ZEXTERN int ZEXPORT compress_z ( Bytef * dest , z_size_t * destLen , const Bytef * source , z_size_t sourceLen )` |
| [`archive\crc32_combine`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2031) | `ZEXTERN uLong ZEXPORT crc32_combine ( uLong , uLong , z_off_t )` |
| [`archive\crc32_combine64`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1994) | `ZEXTERN uLong ZEXPORT crc32_combine64 ( uLong , uLong , z_off64_t )` |
| [`archive\crc32_combine_gen`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2032) | `ZEXTERN uLong ZEXPORT crc32_combine_gen ( z_off_t )` |
| [`archive\crc32_combine_gen64`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1995) | `ZEXTERN uLong ZEXPORT crc32_combine_gen64 ( z_off64_t )` |
| [`archive\crc32_combine_op`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1900) | Give the same result as crc32\_combine(), using op in place of len2. op is is generated from len2 by crc32\_combine\_gen(). `ZEXTERN uLong ZEXPORT crc32_combine_op ( uLong crc1 , uLong crc2 , uLong op )` |
| [`archive\crc32_z`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1876) | Same as crc32(), but with a size\_t length. `ZEXTERN uLong ZEXPORT crc32_z ( uLong crc , const Bytef * buf , z_size_t len )` |
| [`archive\deflateBound_z`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L771) | deflateBound() returns an upper bound on the compressed size after deflation of sourceLen bytes. `ZEXTERN z_size_t ZEXPORT deflateBound_z ( z_streamp strm , z_size_t sourceLen )` |
| [`archive\deflateCopy`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L684) | Sets the destination stream as a complete copy of the source stream. `ZEXTERN int ZEXPORT deflateCopy ( z_streamp dest , z_streamp source )` |
| [`archive\deflateGetDictionary`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L662) | `ZEXTERN int ZEXPORT deflateGetDictionary ( z_streamp strm , Bytef * dictionary , uInt * dictLength )` |
| [`archive\deflateInit2_`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1917) | `ZEXTERN int ZEXPORT deflateInit2_ ( z_streamp strm , int level , int method , int windowBits , int memLevel , int strategy , const char * version , int stream_size )` |
| [`archive\deflateInit_`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1913) | `ZEXTERN int ZEXPORT deflateInit_ ( z_streamp strm , int level , const char * version , int stream_size )` |
| [`archive\deflateParams`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L715) | Dynamically update the compression level and compression strategy. `ZEXTERN int ZEXPORT deflateParams ( z_streamp strm , int level , int strategy )` |
| [`archive\deflatePending`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L788) | deflatePending() returns the number of bytes and bits of output that have been generated, but not yet provided in the available output. `ZEXTERN int ZEXPORT deflatePending ( z_streamp strm , unsigned * pending , int * bits )` |
| [`archive\deflatePrime`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L818) | deflatePrime() inserts bits in the deflate output stream. `ZEXTERN int ZEXPORT deflatePrime ( z_streamp strm , int bits , int value )` |
| [`archive\deflateResetKeep`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2051) | `ZEXTERN int ZEXPORT deflateResetKeep ( z_streamp )` |
| [`archive\deflateSetDictionary`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L618) | Initializes the compression dictionary from the given byte sequence without producing any compressed output. `ZEXTERN int ZEXPORT deflateSetDictionary ( z_streamp strm , const Bytef * dictionary , uInt dictLength )` |
| [`archive\deflateSetHeader`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L835) | deflateSetHeader() provides gzip header information for when a gzip stream is requested by deflateInit2(). deflateSetHeader() may be called after deflateInit2() or deflateReset() and before the first call of deflate(). `ZEXTERN int ZEXPORT deflateSetHeader ( z_streamp strm , gz_headerp head )` |
| [`archive\deflateTune`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L753) | Fine tune deflate's internal compression parameters. `ZEXTERN int ZEXPORT deflateTune ( z_streamp strm , int good_length , int max_lazy , int nice_length , int max_chain )` |
| [`archive\deflateUsed`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L806) | deflateUsed() returns in \*bits the most recent number of deflate bits used in the last byte when flushing to a byte boundary. `ZEXTERN int ZEXPORT deflateUsed ( z_streamp strm , int * bits )` |
| [`archive\get_crc_table`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2046) | `ZEXTERN const z_crc_t FAR * ZEXPORT get_crc_table ( void )` |
| [`archive\gzbuffer`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1433) | `ZEXTERN int ZEXPORT gzbuffer ( gzFile file , unsigned size )` |
| [`archive\gzclearerr`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1802) | Clear the error and end-of-file flags for file. `ZEXTERN void ZEXPORT gzclearerr ( gzFile file )` |
| [`archive\gzclose`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1759) | Flush all pending output for file, if necessary, close file and deallocate the (de)compression state. `ZEXTERN int ZEXPORT gzclose ( gzFile file )` |
| [`archive\gzclose_r`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1772) | `ZEXTERN int ZEXPORT gzclose_r ( gzFile file )` |
| [`archive\gzclose_w`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1773) | Same as gzclose(), but gzclose\_r() is only for use when reading, and gzclose\_w() is only for use when writing or appending. `ZEXTERN int ZEXPORT gzclose_w ( gzFile file )` |
| [`archive\gzdirect`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1735) | `ZEXTERN int ZEXPORT gzdirect ( gzFile file )` |
| [`archive\gzdopen`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1408) | Associate a gzFile with the file descriptor fd. `ZEXTERN gzFile ZEXPORT gzdopen ( int fd , const char * mode )` |
| [`archive\gzeof`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1720) | `ZEXTERN int ZEXPORT gzeof ( gzFile file )` |
| [`archive\gzerror`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1784) | `ZEXTERN const char * ZEXPORT gzerror ( gzFile file , int * errnum )` |
| [`archive\gzflush`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1654) | `ZEXTERN int ZEXPORT gzflush ( gzFile file , int flush )` |
| [`archive\gzfread`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1496) | Read and decompress up to nitems items of size size from file into buf, otherwise operating as gzread() does. `ZEXTERN z_size_t ZEXPORT gzfread ( voidp buf , z_size_t size , z_size_t nitems , gzFile file )` |
| [`archive\gzfwrite`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1536) | Compress and write nitems items of size size from buf to file, duplicating the interface of stdio's fwrite(), with size\_t request and return types. `ZEXTERN z_size_t ZEXPORT gzfwrite ( voidpc buf , z_size_t size , z_size_t nitems , gzFile file )` |
| [`archive\gzgetc`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1620) | Read and decompress one byte from file. gzgetc returns this byte or -1 in case of end of file or error. `ZEXTERN int ZEXPORT gzgetc ( gzFile file )` |
| [`archive\gzgetc_`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1971) | `ZEXTERN int ZEXPORT gzgetc_ ( gzFile file )` |
| [`archive\gzgets`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1595) | Read and decompress bytes from file into buf, until len-1 characters are read, or until a newline character is read and transferred to buf, or an end-of-file condition is encountered. `ZEXTERN char * ZEXPORT gzgets ( gzFile file , char * buf , int len )` |
| [`archive\gzoffset`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2029) | `ZEXTERN z_off_t ZEXPORT gzoffset ( gzFile )` |
| [`archive\gzoffset64`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1992) | `ZEXTERN z_off64_t ZEXPORT gzoffset64 ( gzFile )` |
| [`archive\gzopen`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2026) | `ZEXTERN gzFile ZEXPORT gzopen ( const char * , const char * )` |
| [`archive\gzopen64`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1989) | `ZEXTERN gzFile ZEXPORT gzopen64 ( const char * , const char * )` |
| [`archive\gzopen_w`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2053) | `ZEXTERN gzFile ZEXPORT gzopen_w ( const wchar_t * path , const char * mode )` |
| [`archive\gzprintf`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1556) | `ZEXTERN int ZEXPORTVA gzprintf ( gzFile file , const char * format , ... )` |
| [`archive\gzputc`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1614) | Compress and write c, converted to an unsigned char, into file. gzputc returns the value that was written, or -1 in case of error. `ZEXTERN int ZEXPORT gzputc ( gzFile file , int c )` |
| [`archive\gzputs`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1582) | Compress and write the given null-terminated string s to file, excluding the terminating null character. `ZEXTERN int ZEXPORT gzputs ( gzFile file , const char * s )` |
| [`archive\gzread`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1460) | Read and decompress up to len uncompressed bytes from file into buf. `ZEXTERN int ZEXPORT gzread ( gzFile file , voidp buf , unsigned len )` |
| [`archive\gzrewind`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1692) | `ZEXTERN int ZEXPORT gzrewind ( gzFile file )` |
| [`archive\gzseek`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2027) | `ZEXTERN z_off_t ZEXPORT gzseek ( gzFile , z_off_t , int )` |
| [`archive\gzseek64`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1990) | `ZEXTERN z_off64_t ZEXPORT gzseek64 ( gzFile , z_off64_t , int )` |
| [`archive\gzsetparams`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1449) | Dynamically update the compression level and strategy for file. `ZEXTERN int ZEXPORT gzsetparams ( gzFile file , int level , int strategy )` |
| [`archive\gztell`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2028) | `ZEXTERN z_off_t ZEXPORT gztell ( gzFile )` |
| [`archive\gztell64`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1991) | `ZEXTERN z_off64_t ZEXPORT gztell64 ( gzFile )` |
| [`archive\gzungetc`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1637) | `ZEXTERN int ZEXPORT gzungetc ( int c , gzFile file )` |
| [`archive\gzvprintf`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2058) | `ZEXTERN int ZEXPORTVA gzvprintf ( gzFile file , const char * format , va_list va )` |
| [`archive\gzwrite`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1526) | Compress and write the len uncompressed bytes at buf to file. gzwrite returns the number of uncompressed bytes written, or 0 in case of error or if len is 0. `ZEXTERN int ZEXPORT gzwrite ( gzFile file , voidpc buf , unsigned len )` |
| [`archive\inflateBack`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1142) | inflateBack() does a raw inflate with a single call using a call-back interface for input and output. `ZEXTERN int ZEXPORT inflateBack ( z_streamp strm , in_func in , void FAR * in_desc , out_func out , void FAR * out_desc )` |
| [`archive\inflateBackEnd`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1212) | All memory allocated by inflateBackInit() is freed. `ZEXTERN int ZEXPORT inflateBackEnd ( z_streamp strm )` |
| [`archive\inflateBackInit_`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1923) | `ZEXTERN int ZEXPORT inflateBackInit_ ( z_streamp strm , int windowBits , unsigned char FAR * window , const char * version , int stream_size )` |
| [`archive\inflateCodesUsed`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2049) | `ZEXTERN unsigned long ZEXPORT inflateCodesUsed ( z_streamp )` |
| [`archive\inflateCopy`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L971) | Sets the destination stream as a complete copy of the source stream. `ZEXTERN int ZEXPORT inflateCopy ( z_streamp dest , z_streamp source )` |
| [`archive\inflateGetDictionary`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L937) | `ZEXTERN int ZEXPORT inflateGetDictionary ( z_streamp strm , Bytef * dictionary , uInt * dictLength )` |
| [`archive\inflateGetHeader`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1073) | inflateGetHeader() requests that gzip header information be stored in the provided gz\_header structure. inflateGetHeader() may be called after inflateInit2() or inflateReset(), and before the first call of inflate(). `ZEXTERN int ZEXPORT inflateGetHeader ( z_streamp strm , gz_headerp head )` |
| [`archive\inflateInit2_`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1921) | `ZEXTERN int ZEXPORT inflateInit2_ ( z_streamp strm , int windowBits , const char * version , int stream_size )` |
| [`archive\inflateInit_`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1915) | `ZEXTERN int ZEXPORT inflateInit_ ( z_streamp strm , const char * version , int stream_size )` |
| [`archive\inflateMark`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1045) | This function returns two values, one in the lower 16 bits of the return value, and the other in the remaining upper bits, obtained by shifting the return value down 16 bits. `ZEXTERN long ZEXPORT inflateMark ( z_streamp strm )` |
| [`archive\inflatePrime`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1014) | This function inserts bits in the inflate input stream. `ZEXTERN int ZEXPORT inflatePrime ( z_streamp strm , int bits , int value )` |
| [`archive\inflateReset2`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1000) | This function is the same as inflateReset, but it also permits changing the wrap and window size requests. `ZEXTERN int ZEXPORT inflateReset2 ( z_streamp strm , int windowBits )` |
| [`archive\inflateResetKeep`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2050) | `ZEXTERN int ZEXPORT inflateResetKeep ( z_streamp )` |
| [`archive\inflateSetDictionary`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L914) | Initializes the decompression dictionary from the given uncompressed byte sequence. `ZEXTERN int ZEXPORT inflateSetDictionary ( z_streamp strm , const Bytef * dictionary , uInt dictLength )` |
| [`archive\inflateSync`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L952) | `ZEXTERN int ZEXPORT inflateSync ( z_streamp strm )` |
| [`archive\inflateSyncPoint`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2045) | `ZEXTERN int ZEXPORT inflateSyncPoint ( z_streamp )` |
| [`archive\inflateUndermine`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2047) | `ZEXTERN int ZEXPORT inflateUndermine ( z_streamp , int )` |
| [`archive\inflateValidate`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2048) | `ZEXTERN int ZEXPORT inflateValidate ( z_streamp , int )` |
| [`archive\uncompress2_z`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1341) | Same as uncompress, except that sourceLen is a pointer, where the length of the source is \*sourceLen. `ZEXTERN int ZEXPORT uncompress2_z ( Bytef * dest , z_size_t * destLen , const Bytef * source , z_size_t * sourceLen )` |
| [`archive\uncompress_z`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1321) | Decompresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer. `ZEXTERN int ZEXPORT uncompress_z ( Bytef * dest , z_size_t * destLen , const Bytef * source , z_size_t sourceLen )` |
| [`archive\zlibCompileFlags`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1220) | `ZEXTERN uLong ZEXPORT zlibCompileFlags ( void )` |
| [`archive\zlibVersion`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L224) | The application can compare zlibVersion and ZLIB\_VERSION for consistency. `ZEXTERN const char * ZEXPORT zlibVersion ( void )` |
| [`archive\zlib__adler32`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1819) | Update a running Adler-32 checksum with the bytes buf\[0..len-1\] and return the updated checksum. `ZEXTERN uLong ZEXPORT adler32 ( uLong adler , const Bytef * buf , uInt len )` |
| [`archive\zlib__compress`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1275) | `ZEXTERN int ZEXPORT compress ( Bytef * dest , uLongf * destLen , const Bytef * source , uLong sourceLen )` |
| [`archive\zlib__compress2`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1292) | `ZEXTERN int ZEXPORT compress2 ( Bytef * dest , uLongf * destLen , const Bytef * source , uLong sourceLen , int level )` |
| [`archive\zlib__compressBound`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1311) | `ZEXTERN uLong ZEXPORT compressBound ( uLong sourceLen )` |
| [`archive\zlib__crc32`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1858) | Update a running CRC-32 with the bytes buf\[0..len-1\] and return the updated CRC-32. `ZEXTERN uLong ZEXPORT crc32 ( uLong crc , const Bytef * buf , uInt len )` |
| [`archive\zlib__deflate`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L254) | deflate compresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full. `ZEXTERN int ZEXPORT deflate ( z_streamp strm , int flush )` |
| [`archive\zlib__deflateBound`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L770) | `ZEXTERN uLong ZEXPORT deflateBound ( z_streamp strm , uLong sourceLen )` |
| [`archive\zlib__deflateEnd`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L367) | All dynamically allocated data structures for this stream are freed. `ZEXTERN int ZEXPORT deflateEnd ( z_streamp strm )` |
| [`archive\zlib__deflateReset`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L704) | This function is equivalent to deflateEnd followed by deflateInit, but does not free and reallocate the internal compression state. `ZEXTERN int ZEXPORT deflateReset ( z_streamp strm )` |
| [`archive\zlib__inflate`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L405) | inflate decompresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full. `ZEXTERN int ZEXPORT inflate ( z_streamp strm , int flush )` |
| [`archive\zlib__inflateEnd`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L525) | All dynamically allocated data structures for this stream are freed. `ZEXTERN int ZEXPORT inflateEnd ( z_streamp strm )` |
| [`archive\zlib__inflateReset`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L989) | This function is equivalent to inflateEnd followed by inflateInit, but does not free and reallocate the internal decompression state. `ZEXTERN int ZEXPORT inflateReset ( z_streamp strm )` |
| [`archive\zlib__uncompress`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1319) | `ZEXTERN int ZEXPORT uncompress ( Bytef * dest , uLongf * destLen , const Bytef * source , uLong sourceLen )` |
| [`archive\zlib__uncompress2`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1339) | `ZEXTERN int ZEXPORT uncompress2 ( Bytef * dest , uLongf * destLen , const Bytef * source , uLong * sourceLen )` |
| [`archive\zlib__zError`](../../third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2044) | `ZEXTERN const char * ZEXPORT zError ( int )` |

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
