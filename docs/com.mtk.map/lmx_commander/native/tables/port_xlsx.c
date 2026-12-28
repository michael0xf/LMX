/* Compile instead of the stock read_posix.c adapter, never alongside it.
 * The Expat handlers and cursor are private to the bundled XLSX I/O.
 * Observe c, f and v while its normal MiniZip stream is suspended between
 * cells. No second copy of the worksheet or shared string table. */
#include <read_posix.c>
#include "port_xlsx.h"

static void XMLCALL nc_value_start(void *raw, const XML_Char *name, const XML_Char **attrs)
{
    struct data_sheet_callback_data *d = raw;
    int *flags = d->callbackdata;
    if (!XML_Char_icmp_ins(name, "f")) *flags |= NC_X_FORMULA;
    if (!XML_Char_icmp_ins(name, "v") || !XML_Char_icmp_ins(name, "t")) *flags |= NC_X_VALUE;
    data_sheet_expat_callback_find_value_start(raw, name, attrs);
}

static void XMLCALL nc_cell_start(void *raw, const XML_Char *name, const XML_Char **attrs)
{
    struct data_sheet_callback_data *d = raw;
    data_sheet_expat_callback_find_cell_start(raw, name, attrs);
    if (XML_Char_icmp_ins(name, "c")) return;
    const char *type = get_expat_attr_by_name(attrs, "t");
    const char *style = get_expat_attr_by_name(attrs, "s");
    int *flags = d->callbackdata;
    *flags = style && strcmp(style, "0") ? NC_X_STYLE : 0;
    if (type && strcmp(type, "n")) {
        if (!strcmp(type,"s") || !strcmp(type,"inlineStr") || !strcmp(type,"str")) *flags |= NC_X_TEXT;
        else if (!strcmp(type,"e")) *flags |= NC_X_ERROR;
        else *flags |= NC_X_OTHER;
    }
    XML_SetStartElementHandler(d->xmlparser, nc_value_start);
}

int nc_xlsx_state(xlsxioreadersheet h)
{
    if (!h || !h->zipfile || !h->processcallbackdata.xmlparser) return -1;
    XML_ParsingStatus state;
    XML_GetParsingStatus(h->processcallbackdata.xmlparser, &state);
    if (state.parsing == XML_FINISHED && state.finalBuffer) {
        /* The iterator requests a buffer after resuming the last row. Expat
         * reports XML_ERROR_FINISHED on that request after a clean EOF. */
        enum XML_Error error = XML_GetErrorCode(h->processcallbackdata.xmlparser);
        return error == XML_ERROR_NONE || error == XML_ERROR_FINISHED ? 1 : -1;
    }
    return 0;
}

char *nc_xlsx_cell(xlsxioreadersheet h, int *flags)
{
    struct data_sheet_callback_data *d = &h->processcallbackdata;
    /* The NO_CALLBACK iterator never calls an application listener. Keep
     * the flags word across the synthetic empty cells preceding a real one. */
    void *saved = d->callbackdata;
    d->callbackdata = flags;
    XML_SetStartElementHandler(d->xmlparser, nc_cell_start);
    char *value = xlsxioread_sheet_next_cell(h);
    d->callbackdata = saved;
    *flags &= ~NC_X_GAP;
    if (h->paddingrow || h->lastcolnr != d->colnr) *flags |= NC_X_GAP;
    return value;
}
