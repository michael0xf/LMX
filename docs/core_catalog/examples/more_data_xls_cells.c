#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <xls.h>
#include "xls_fixture.inc"

int main(void)
{
    xls_error_t error = LIBXLS_OK;
    xlsWorkBook *book = xls_open_buffer(xls_fixture, sizeof xls_fixture, "UTF-8", &error);
    xlsWorkSheet *sheet;
    xlsCell *first, *eighth;
    assert(book != NULL && error == LIBXLS_OK && book->sheets.count > 0);
    sheet = xls_getWorkSheet(book, 0);
    assert(sheet != NULL && xls_parseWorkSheet(sheet) == LIBXLS_OK);
    first = xls_cell(sheet, 0, 0); eighth = xls_cell(sheet, 0, 7);
    assert(first != NULL && first->str != NULL && strcmp(first->str, "a") == 0);
    assert(eighth != NULL && eighth->str != NULL && strcmp(eighth->str, "h") == 0);
    xls_close_WS(sheet); xls_close_WB(book);
    puts("XLS cells: A1=a, H1=h");
    return 0;
}
