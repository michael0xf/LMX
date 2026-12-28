#ifndef NC_XLSX_STREAM_H
#define NC_XLSX_STREAM_H

#include <stdio.h>
#include <xlsxio_write.h>

/* MiniZip borrows this binary stream. The document owner closes it. */
xlsxiowriter nc_xlsx_writer(FILE *file, const char *title);
typedef struct { char data[8192]; } NcTableReadBuffer;

#endif
