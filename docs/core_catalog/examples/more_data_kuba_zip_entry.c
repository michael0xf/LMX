#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "zip.h"

int main(void)
{
    struct zip_t *archive = zip_open("notes.zip", 6, 'w');
    char text[6] = {0};
    assert(archive != NULL);
    assert(zip_entry_open(archive, "notes.txt") == 0);
    assert(zip_entry_write(archive, "hello", 5) == 0);
    assert(zip_entry_close(archive) == 0);
    zip_close(archive);
    archive = zip_open("notes.zip", 0, 'r');
    assert(archive != NULL && zip_entry_open(archive, "notes.txt") == 0);
    assert(zip_entry_size(archive) == 5);
    assert(zip_entry_noallocread(archive, text, 5) == 5 && strcmp(text, "hello") == 0);
    assert(zip_entry_close(archive) == 0);
    zip_close(archive);
    assert(remove("notes.zip") == 0);
    puts("ZIP notes.txt: hello");
    return 0;
}
