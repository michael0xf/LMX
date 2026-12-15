#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "zip.h"
#include "unzip.h"

int main(void)
{
    zipFile writer = zipOpen("value.zip", APPEND_STATUS_CREATE);
    unzFile reader;
    char text[3] = {0};
    assert(writer != NULL);
    assert(zipOpenNewFileInZip(writer, "value.txt", NULL, NULL, 0, NULL, 0, NULL, Z_DEFLATED, 6) == ZIP_OK);
    assert(zipWriteInFileInZip(writer, "42", 2) == ZIP_OK);
    assert(zipCloseFileInZip(writer) == ZIP_OK && zipClose(writer, NULL) == ZIP_OK);
    reader = unzOpen("value.zip"); assert(reader != NULL);
    assert(unzLocateFile(reader, "value.txt", 1) == UNZ_OK && unzOpenCurrentFile(reader) == UNZ_OK);
    assert(unzReadCurrentFile(reader, text, 2) == 2 && strcmp(text, "42") == 0);
    assert(unzReadCurrentFile(reader, text + 2, 1) == 0);
    assert(unzCloseCurrentFile(reader) == UNZ_OK && unzClose(reader) == UNZ_OK);
    assert(remove("value.zip") == 0);
    puts("MiniZip value.txt: 42; checksum valid");
    return 0;
}
