#ifndef NC_PORT_ZIP_CHECK_H
#define NC_PORT_ZIP_CHECK_H
#include <stdint.h>
#include <port_table_file.h>
#include <miniz.h>

#ifndef NC_ZC_FILE_LIMIT
#define NC_ZC_FILE_LIMIT (256ULL*1024*1024)
#endif
#ifndef NC_ZC_TOTAL_LIMIT
#define NC_ZC_TOTAL_LIMIT (1024ULL*1024*1024)
#endif

/* Keep only the fields used by the detail pane after cancellation. The L2
   directory owns the full names, including names too long for m_filename. */
typedef struct {
    unsigned long long packed, unpacked;
    unsigned int crc;
    unsigned short method, skip;
} NcZcEntry;
typedef struct {
    mz_zip_archive zip;
    mz_zip_reader_extract_iter_state *iter;
    FILE *file;
    char *path;
    CmdFsStat stamp;
    NcZcEntry *entries;
    int count, stale;
    unsigned long long total, packed, unpacked;
    unsigned int crc;
    int method;
    unsigned char block[65536];
} NcZc;

static char *nc_zc_reason;
static char *nc_zc_error(void) { return nc_zc_reason; }

/* miniz loads the central directory before its entry count is available.
   Bound the directory allocation without limiting the size of a stored file. */
static void *nc_zc_resize(void *opaque,void *p,size_t n,size_t size) {
    (void)opaque;
    return n && size>(32U*1024*1024)/n ? NULL : realloc(p,n*size);
}
static void *nc_zc_alloc(void *opaque,size_t n,size_t size) {
    return nc_zc_resize(opaque,NULL,n,size);
}
static mz_zip_archive *nc_zc_zip(NcZc *z) {
    return z && z->zip.m_pState ? &z->zip : NULL;
}
static int nc_zc_current(NcZc *z) {
    if (!z || z->stale) return 0;
    if (!nc_tf_current(&z->stamp,z->path)) z->stale=1;
    return !z->stale;
}
static void nc_zc_stop(NcZc *z) {
    if (!z) return;
    if (z->iter) mz_zip_reader_extract_iter_free(z->iter);
    z->iter=NULL;
    if (z->zip.m_pState && !mz_zip_reader_end(&z->zip)) z->stale=1;
    /* MZ_ZIP_TYPE_CFILE leaves the stream with the caller. */
    if (z->file) {
        CmdFsStat now;
        if (fstat(fileno(z->file),&now) || !nm_equal(&z->stamp,&now)) z->stale=1;
        if (fclose(z->file)) z->stale=1;
        z->file=NULL;
    }
}
static void nc_zc_free(NcZc *z) {
    if (!z) return;
    nc_zc_stop(z);
    free(z->path);
    free(z->entries);
    free(z);
}
static NcZc *nc_zc_open(const char *path) {
    nc_zc_reason="Недостаточно памяти для проверки ZIP";
    NcZc *z=calloc(1,sizeof *z);
    if (!z) return NULL;
    nc_zc_reason="Не удалось открыть местный файл ZIP";
    if (!path || !(z->path=strdup(path))) goto fail;
    int fd=nc_tf_source(path);
    if (!(z->file=nc_tf_stream(fd,"rb")) || fstat(fd,&z->stamp)) goto fail;
    nc_zc_reason="Не найден конец центрального каталога ZIP";
    if (z->stamp.st_size<22) goto fail;
    z->zip.m_pAlloc=nc_zc_alloc;
    z->zip.m_pRealloc=nc_zc_resize;
    if (!mz_zip_reader_init_cfile(&z->zip,z->file,(mz_uint64)z->stamp.st_size,
                                  MZ_ZIP_FLAG_DO_NOT_SORT_CENTRAL_DIRECTORY)) {
        switch (mz_zip_get_last_error(&z->zip)) {
        case MZ_ZIP_FAILED_FINDING_CENTRAL_DIR: case MZ_ZIP_NOT_AN_ARCHIVE: break;
        case MZ_ZIP_UNSUPPORTED_MULTIDISK: nc_zc_reason="Многотомный ZIP не поддерживается"; break;
        case MZ_ZIP_UNSUPPORTED_ENCRYPTION: nc_zc_reason="Каталог ZIP зашифрован"; break;
        case MZ_ZIP_ALLOC_FAILED: nc_zc_reason="Недостаточно памяти или каталог ZIP больше 32 МиБ"; break;
        case MZ_ZIP_FILE_READ_FAILED: nc_zc_reason="Не удалось прочитать каталог ZIP"; break;
        default: nc_zc_reason="Повреждён центральный каталог ZIP";
        }
        goto fail;
    }
    nc_zc_reason="В ZIP больше 10 000 записей";
    if (mz_zip_reader_get_num_files(&z->zip)>10000) goto fail;
    z->count=(int)mz_zip_reader_get_num_files(&z->zip);
    nc_zc_reason="Недостаточно памяти для проверки ZIP";
    if (z->count && !(z->entries=calloc((size_t)z->count,sizeof *z->entries))) goto fail;
    nc_zc_reason="Повреждена запись каталога ZIP";
    for (int i=0;i<z->count;i++) {
        mz_zip_archive_file_stat f;
        if (!mz_zip_reader_file_stat(&z->zip,(mz_uint)i,&f)) goto fail;
        NcZcEntry *e=z->entries+i;
        e->packed=f.m_comp_size;
        e->unpacked=f.m_uncomp_size;
        e->crc=f.m_crc32;
        e->method=f.m_method;
        e->skip=f.m_is_directory?2:f.m_is_encrypted?3:!f.m_is_supported?4:0;
    }
    nc_zc_reason="Архив изменился при чтении каталога";
    if (!nc_zc_current(z)) goto fail;
    nc_zc_reason="";
    return z;
fail:
    nc_zc_free(z);
    return NULL;
}
static int nc_zc_info(NcZc *z,int i) {
    if (!z || i<0 || i>=z->count) return 0;
    const NcZcEntry *e=z->entries+i;
    z->packed=e->packed;
    z->unpacked=e->unpacked;
    z->crc=e->crc;
    z->method=e->method;
    return 1;
}

/* 0 reading, 1 verified, 2 directory, 3 encrypted, 4 unsupported,
   5 file limit, 6 total limit, 7 CRC, 8 corrupt, 9 source lost. */
static int nc_zc_begin(NcZc *z,int i) {
    if (!nc_zc_zip(z) || !nc_zc_current(z)) return 9;
    if (z->iter || i<0 || i>=z->count) return 8;
    const NcZcEntry *e=z->entries+i;
    if (e->skip) return e->skip;
    if (z->total>=NC_ZC_TOTAL_LIMIT) return 6;
    if (e->unpacked>NC_ZC_FILE_LIMIT) return 5;
    mz_zip_clear_last_error(&z->zip);
    z->iter=mz_zip_reader_extract_iter_new(&z->zip,(mz_uint)i,0);
    if (z->iter) return 0;
    return mz_zip_get_last_error(&z->zip)==MZ_ZIP_FILE_READ_FAILED ? 9 : 8;
}
static int nc_zc_step(NcZc *z) {
    if (!z || !z->iter) return 9;
    mz_zip_reader_extract_iter_state *it=z->iter;
    mz_uint64 before=it->out_buf_ofs;
    size_t n=sizeof z->block;
    if (n>NC_ZC_FILE_LIMIT-before) n=(size_t)(NC_ZC_FILE_LIMIT-before);
    if (n>NC_ZC_TOTAL_LIMIT-z->total) n=(size_t)(NC_ZC_TOTAL_LIMIT-z->total);
    mz_zip_reader_extract_iter_read(it,z->block,n);
    /* miniz 3.1.2 increments out_buf_ofs even when a bad length causes
       iter_read to omit the last copied block from its return value. */
    z->total+=it->out_buf_ofs-before;
    int result;
    if (!nc_zc_current(z) || mz_zip_peek_last_error(&z->zip)==MZ_ZIP_FILE_READ_FAILED)
        result=9;
    else if (it->status<TINFL_STATUS_DONE) result=8;
    else if (it->out_blk_remain || it->status!=TINFL_STATUS_DONE ||
             (!it->file_stat.m_method && it->comp_remaining)) {
        if (it->out_buf_ofs>=NC_ZC_FILE_LIMIT) result=5;
        else if (z->total>=NC_ZC_TOTAL_LIMIT) result=6;
        else if (it->out_buf_ofs==before) result=8;
        else return 0;
    } else if (it->out_buf_ofs!=it->file_stat.m_uncomp_size ||
               it->read_buf_avail || it->comp_remaining) result=8;
    /* The iterator reports a CRC mismatch as a generic decompression error
       on free. Distinguish it from a truncated stream while the CRC is live. */
    else if (it->file_crc32!=it->file_stat.m_crc32) result=7;
    else result=1;
    if (!mz_zip_reader_extract_iter_free(it) && result==1) result=8;
    z->iter=NULL;
    return result;
}
#endif
