#include <assert.h>
#include <stdio.h>
#include "microtar.h"
#include <string.h>

int main(void) {
    mtar_t tar;
    mtar_header_t header;
    const char text[] = "milk, bread";
    char restored[12] = {0};
    assert(mtar_open(&tar, "notes.tar", "w") == MTAR_ESUCCESS);
    assert(mtar_write_file_header(&tar, "notes.txt", 11) == MTAR_ESUCCESS);
    assert(mtar_write_data(&tar, text, 11) == MTAR_ESUCCESS);
    assert(mtar_finalize(&tar) == MTAR_ESUCCESS);
    assert(mtar_close(&tar) == MTAR_ESUCCESS);
    assert(mtar_open(&tar, "notes.tar", "r") == MTAR_ESUCCESS);
    assert(mtar_find(&tar, "notes.txt", &header) == MTAR_ESUCCESS);
    assert(header.size == 11);
    assert(mtar_read_data(&tar, restored, 11) == MTAR_ESUCCESS);
    assert(strcmp(restored, text) == 0);
    assert(mtar_close(&tar) == MTAR_ESUCCESS);
    assert(remove("notes.tar") == 0);
    puts("TAR: notes.txt contains 11 bytes");
    return 0;
}
