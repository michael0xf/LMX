#include "common.h"
#include "ports/pdf-memory.c"

int main(void)
{
    unsigned char data[65536] = {0};
    struct output o = {data, sizeof data - 1, 0};
    pdfio_file_t *f = lmx_pdf_open(&o);
    CHECK(f);
    pdfio_stream_t *p = pdfioFileCreatePage(f, 0);
    CHECK(p);
    CHECK(pdfioStreamPuts(p, "0 0 12 12 re f\n"));
    CHECK(pdfioStreamClose(p));
    CHECK(pdfioFileClose(f));
    CHECK(o.used >= 10);
    fwrite(data, 1, 5, stdout);
    putchar(' ');
    size_t i = 0;
    while (i + 5 <= o.used && memcmp(data + i, "%%EOF", 5))
        i++;
    CHECK(i + 5 <= o.used);
    fwrite(data + i, 1, 5, stdout);
    return 0;
}
