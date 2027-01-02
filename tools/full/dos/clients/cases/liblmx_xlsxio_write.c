#include "common.h"
#include "xlsxio_write.h"
#include "xlsxio_read.h"

int main(void)
{
    xlsxiowriter w = xlsxiowrite_open("book.xls", "Results");
    CHECK(w);
    xlsxiowrite_add_cell_string(w, "Ядро");
    xlsxiowrite_add_cell_int(w, 42);
    xlsxiowrite_next_row(w);
    CHECK(!xlsxiowrite_close(w));
    xlsxioreader r = xlsxioread_open("book.xls");
    CHECK(r);
    xlsxioreadersheet s = xlsxioread_sheet_open(r, "Results", 0);
    CHECK(s && xlsxioread_sheet_next_row(s));
    for (int i = 0; i < 2; i++) {
        char *text = xlsxioread_sheet_next_cell(s);
        CHECK(text);
        printf("%s%s", i ? " " : "", text);
        xlsxioread_free(text);
    }
    xlsxioread_sheet_close(s);
    xlsxioread_close(r);
    return 0;
}
