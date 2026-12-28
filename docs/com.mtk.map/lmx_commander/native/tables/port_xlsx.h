#ifndef NC_PORT_XLSX_H
#define NC_PORT_XLSX_H
#include <xlsxio_read.h>
#include <xlsxio_write.h>

/* A stack buffer for decNumber and snprintf. It is never retained in the
 * graph or stored per cell. */
typedef struct { char text[64]; } NcSheetDigits;

/* The value iterator returns the same "" for a gap and a formula without
 * a cached value. Supply the attributes of its current cell alongside it. */
enum {
    NC_X_TEXT=1, NC_X_ERROR=2, NC_X_FORMULA=4, NC_X_VALUE=8,
    NC_X_STYLE=16, NC_X_OTHER=32, NC_X_GAP=64
};
int nc_xlsx_state(xlsxioreadersheet sheet);
char *nc_xlsx_cell(xlsxioreadersheet sheet, int *attributes);
#endif
