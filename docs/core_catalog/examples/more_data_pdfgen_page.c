#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "pdfgen.h"

int main(void)
{
    struct pdf_doc *document = pdf_create(200, 100, NULL);
    struct pdf_object *page;
    float width;
    char signature[5];
    FILE *file = tmpfile();
    assert(document != NULL && file != NULL);
    assert(pdf_set_font(document, "Courier") == 0);
    page = pdf_append_page(document);
    assert(page != NULL);
    assert(pdf_add_text(document, page, "Hello", 10, 20, 50, PDF_BLACK) == 0);
    assert(pdf_get_font_text_width(document, "Courier", "Hello", 10, &width) == 0 && width > 29.95f && width < 29.97f);
    assert(pdf_save_file(document, file) == 0);
    rewind(file);
    assert(fread(signature, 1, 5, file) == 5 && memcmp(signature, "%PDF-", 5) == 0);
    assert(fclose(file) == 0);
    pdf_destroy(document);
    puts("PDF page: 200 x 100; text width: 29.96");
    return 0;
}
