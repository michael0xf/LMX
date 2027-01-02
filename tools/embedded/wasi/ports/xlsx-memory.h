/* WASI without preopened directories: direct the ZIP to an owned buffer.
 * This adapter is included in the generated WASI view of xlsxio_write.c. */
struct lmx_xlsx_output {
    char *data;
    size_t size;
};
static void *memory_open(void *opaque, const char *name, int mode) {
    struct lmx_xlsx_output *result = opaque;
    return open_memstream(&result->data, &result->size);
}
static uLong memory_read(void *ctx, void *f, void *dst, uLong count) {
    return fread(dst, 1, count, f);
}
static uLong memory_write(void *ctx, void *f, const void *src, uLong count) {
    return fwrite(src, 1, count, f);
}
static long memory_tell(void *ctx, void *f) { return ftell(f); }
static long memory_seek(void *ctx, void *f, uLong offset, int origin) {
    return fseek(f, offset, origin);
}
static int memory_close(void *ctx, void *f) { return fclose(f); }
static int memory_error(void *ctx, void *f) { return ferror(f); }

static zipFile open_zip(const char *name, struct lmx_xlsx_output *result) {
    if (!result) return zipOpen(name, 0);
    zlib_filefunc_def io = {
        memory_open, memory_read, memory_write, memory_tell,
        memory_seek, memory_close, memory_error, result
    };
    return zipOpen2(name, APPEND_STATUS_CREATE, NULL, &io);
}

static xlsxiowriter open_workbook(const char *, const char *, struct lmx_xlsx_output *);
xlsxiowriter xlsxiowrite_open(const char *filename, const char *sheet) {
    return open_workbook(filename, sheet, NULL);
}
xlsxiowriter lmx_xlsx_open(struct lmx_xlsx_output *result, const char *sheet) {
    if (!result) return NULL;
    result->data = NULL;
    result->size = 0;
    return open_workbook("memory.xlsx", sheet, result);
}
