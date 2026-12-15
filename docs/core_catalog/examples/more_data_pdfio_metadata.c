#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <pdfio.h>

int main(void)
{
    pdfio_rect_t box = {0, 0, 200, 100};
    pdfio_file_t *file = pdfioFileCreate("notes.pdf", "1.7", &box, &box, NULL, NULL);
    pdfio_dict_t *page;
    pdfio_stream_t *stream;
    assert(file != NULL);
    pdfioFileSetTitle(file, "Field notes");
    page = pdfioDictCreate(file); assert(page != NULL);
    stream = pdfioFileCreatePage(file, page); assert(stream != NULL);
    assert(pdfioStreamClose(stream)); assert(pdfioFileClose(file));
    file = pdfioFileOpen("notes.pdf", NULL, NULL, NULL, NULL); assert(file != NULL);
    assert(pdfioFileGetNumPages(file) == 1 && strcmp(pdfioFileGetTitle(file), "Field notes") == 0);
    assert(pdfioFileClose(file)); assert(remove("notes.pdf") == 0);
    puts("PDF title: Field notes; pages: 1");
    return 0;
}
