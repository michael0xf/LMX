#include <assert.h>
#include <stdio.h>
#include <stdint.h>
#include <xlsxio_write.h>
#include <xlsxio_read.h>

int main(void)
{
    xlsxiowriter writer = xlsxiowrite_open("values.xlsx", "Measures");
    xlsxioreader reader;
    xlsxioreadersheet sheet;
    int64_t first, second;
    assert(writer != NULL);
    xlsxiowrite_add_cell_int(writer, 12); xlsxiowrite_add_cell_int(writer, 30);
    xlsxiowrite_next_row(writer); assert(xlsxiowrite_close(writer) == 0);
    reader = xlsxioread_open("values.xlsx"); assert(reader != NULL);
    sheet = xlsxioread_sheet_open(reader, "Measures", XLSXIOREAD_SKIP_EMPTY_ROWS);
    assert(sheet != NULL && xlsxioread_sheet_next_row(sheet));
    assert(xlsxioread_sheet_next_cell_int(sheet, &first) && first == 12);
    assert(xlsxioread_sheet_next_cell_int(sheet, &second) && second == 30);
    assert(first + second == 42);
    xlsxioread_sheet_close(sheet); xlsxioread_close(reader);
    assert(remove("values.xlsx") == 0);
    puts("XLSX Measures: 12 + 30 = 42");
    return 0;
}
