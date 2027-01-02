#include "common.h"
#include "pdfgen/pdfgen.h"

int main(void)
{
    struct pdf_doc *p = pdf_create(300, 400, 0);
    CHECK(p && pdf_append_page(p));
    printf("%.0f %.0f", pdf_width(p), pdf_height(p));
    pdf_destroy(p);
    return 0;
}
