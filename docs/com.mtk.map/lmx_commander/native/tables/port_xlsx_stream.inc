/* Included in the private build of xlsxio_write.c. Keep its workbook XML,
 * escaping, logical row and cell emitters. Replace only archive output.
 * No producer/consumer pair. Each call writes to the owner's MiniZip handle
 * and a failure remains visible all the way to xlsxiowrite_close. */
#include "port_xlsx_stream.h"
#include <limits.h>

static void nc_sheet_bytes(xlsxiowriter h, const char *bytes, size_t n) {
    if (h->failed) return;
    if (n > UINT_MAX || zipWriteInFileInZip(h->zip, bytes, (unsigned)n) != ZIP_OK)
        h->failed = 1;
}

/* The unbounded field text is already formatted by write_cell_data. Pass
 * it through directly. The small XML tags fit on the stack. */
static void nc_sheet_emit(xlsxiowriter h, const char *format, ...) {
    if (h->failed) return;
    va_list args;
    va_start(args, format);
    if (!strcmp(format, "%s")) {
        const char *text = va_arg(args, const char *);
        nc_sheet_bytes(h, text, strlen(text));
    } else {
        char tag[256];
        int size = vsnprintf(tag, sizeof tag, format, args);
        if (size < 0 || (size_t)size >= sizeof tag) h->failed = 1;
        else nc_sheet_bytes(h, tag, (size_t)size);
    }
    va_end(args);
}

static int nc_sheet_begin(xlsxiowriter h, const char *name) {
    if (!h->failed && zipOpenNewFileInZip(h->zip, name, NULL, NULL, 0,
            NULL, 0, NULL, Z_DEFLATED, 9) == ZIP_OK) return 1;
    h->failed = 1;
    return 0;
}

static void nc_sheet_part(xlsxiowriter h, const char *name, const char *xml) {
    if (!nc_sheet_begin(h, name)) return;
    nc_sheet_bytes(h, xml, strlen(xml));
    if (zipCloseFileInZip(h->zip) != ZIP_OK) h->failed = 1;
}

static xlsxiowriter nc_sheet_archive(zipFile zip, const char *title) {
    if (!zip) return NULL;
    xlsxiowriter h = calloc(1, sizeof *h);
    if (!h) { zipClose(zip, NULL); return NULL; }
    h->zip = zip;
    nc_sheet_part(h, XML_FILENAME_CONTENTTYPES, content_types_xml);
    nc_sheet_part(h, XML_FOLDER_DOCPROPS XML_FILENAME_DOCPROPS_CORE, docprops_core_xml);
    nc_sheet_part(h, XML_FOLDER_DOCPROPS XML_FILENAME_DOCPROPS_APP, docprops_app_xml);
    nc_sheet_part(h, XML_FOLDER_RELS XML_FILENAME_RELS, rels_xml);
    nc_sheet_part(h, XML_FOLDER_XL XML_FILENAME_XL_STYLES, styles_xml);
    nc_sheet_part(h, XML_FOLDER_XL XML_FOLDER_RELS XML_FILENAME_XL_WORKBOOK_RELS, workbook_rels_xml);
    char *sheet = strdup(title ? title : "Sheet1");
    char *xml = NULL;
    size_t length = 0;
    if (!sheet || !fix_xml_special_chars(&sheet) ||
        append_data(&xml, &length, workbook_xml, sheet) < 0) h->failed = 1;
    if (!h->failed) nc_sheet_part(h, XML_FOLDER_XL XML_FILENAME_XL_WORKBOOK, xml);
    free(xml);
    free(sheet);
    nc_sheet_part(h, XML_FOLDER_XL XML_FILENAME_XL_SHAREDSTRINGS, sharedstrings_xml);
    if (!nc_sheet_begin(h, XML_FOLDER_XL XML_FOLDER_WORKSHEETS XML_FILENAME_XL_WORKSHEET1)) {
        zipClose(zip, NULL);
        free(h);
        return NULL;
    }
    /* Commander measures columns independently. Skip XLSX I/O's five-row
     * width probe, including its temporary linked list of column widths. */
    h->pcurrentcolumn = &h->columninfo;
    h->sheetopen = 1;
    nc_sheet_emit(h, "%s", worksheet_xml_begin);
    nc_sheet_emit(h, "%s", worksheet_xml_start_data);
    return h;
}

static voidpf ZCALLBACK nc_sheet_open(voidpf file, const void *path, int mode) {
    (void)path; (void)mode;
    return file;
}
static int ZCALLBACK nc_sheet_flush(voidpf file, voidpf stream) {
    (void)file;
    return fflush((FILE *)stream) || ferror((FILE *)stream);
}

xlsxiowriter nc_xlsx_writer(FILE *file, const char *title) {
    if (!file) return NULL;
    zlib_filefunc64_def io;
    fill_fopen64_filefunc(&io);
    io.opaque = file;
    io.zopen64_file = nc_sheet_open;
    io.zclose_file = nc_sheet_flush;
    return nc_sheet_archive(zipOpen2_64(NULL, APPEND_STATUS_CREATE, NULL, &io), title);
}

/* Keep the upstream path entry for the isolated library check. Commander
 * always passes the already-open UTF-8-aware temporary file above. */
DLL_EXPORT_XLSXIO xlsxiowriter xlsxiowrite_open(const char *path, const char *title) {
    return path ? nc_sheet_archive(zipOpen(path, APPEND_STATUS_CREATE), title) : NULL;
}

DLL_EXPORT_XLSXIO int xlsxiowrite_close(xlsxiowriter h) {
    if (!h) return -1;
    if (h->rowopen) nc_sheet_emit(h, "</row>" OPTIONAL_LINE_BREAK);
    nc_sheet_emit(h, "%s", worksheet_xml_end);
    int failed = h->failed;
    if (zipCloseFileInZip(h->zip) != ZIP_OK) failed = 1;
    if (zipClose(h->zip, NULL) != ZIP_OK) failed = 1;
    free(h);
    return failed ? -1 : 0;
}
