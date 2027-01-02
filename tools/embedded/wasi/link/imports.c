/* These imports are resolved from the Full reactor when the LMX program
 * is instantiated. The host copies the ZIP path between the two heaps. */
#include <sqlite3.h>
#include <lz4.h>
#include <zstd.h>
#include <miniz.h>
#define LMX_IMPORT(name) __attribute__((import_module("lmx_full"),import_name(#name)))
LMX_IMPORT(sqlite3_libversion_number) int lib_sqlite(void);
LMX_IMPORT(LZ4_versionNumber) int lib_lz4(void);
LMX_IMPORT(ZSTD_versionNumber) unsigned lib_zstd(void);
LMX_IMPORT(mz_zip_validate_file_archive) mz_bool lib_zip(const char *,mz_uint,mz_zip_error *);
int sqlite3_libversion_number(void) {return lib_sqlite();}
int LZ4_versionNumber(void) {return lib_lz4();}
unsigned ZSTD_versionNumber(void) {return lib_zstd();}
mz_bool mz_zip_validate_file_archive(const char *file, mz_uint flags, mz_zip_error *error) {
    return lib_zip(file,flags,error);
}
