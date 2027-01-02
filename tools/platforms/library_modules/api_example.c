/* Offline C client for the 233-r34 test catalogue. Run in a fresh SDK copy. */
#include "lmx_loader.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#define Z   "libz@linux-x86_64-gnu\t233-r34"
#define SQL "liblmx_sqlite3@linux-x86_64-gnu\t233-r34"
#define LZ  "liblmx_sys_lz4@linux-x86_64-gnu\t233-r34"
#define FILE_OF(name) "data/modules/" name "@233-r34/" name ".a"

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    const char *folder = argv[1];
    size_t needed = 0, size = 0, done = 0;

    /* Read the embedded catalogue without a payload directory or network. */
    assert(lmx_loader_list(NULL, 0, 0, NULL, 0, &needed) == 0 && needed > 1);
    char *list = malloc(needed + 1);
    assert(list);
    memset(list, 'X', needed + 1);
    assert(lmx_loader_list(NULL, 0, 0, list, needed - 1, &size) == 1);
    assert(size == needed && !list[0] && list[needed - 1] == 'X');
    assert(lmx_loader_list(NULL, 0, 0, list, needed, &size) == 0);
    assert(size == needed && strlen(list) == needed - 1 && list[needed] == 'X');
    int count = 0;
    for (const char *p = list; *p; ++p) if (*p == '\n') ++count;
    assert(count == 198 && strstr(list, Z "\tc99\t") &&
           strstr(list, SQL "\tc99\t") && strstr(list, LZ "\tc99\t"));
    free(list);

    /* Invalid requests must leave even the first valid item untouched. */
    assert(lmx_loader_install(Z, folder, 0, 0, &done) == 2 && done == 0);
    assert(lmx_loader_install(Z "\nunknown\t9", folder, 0, 1, &done) == 2 && done == 0);
    assert(lmx_loader_install(Z "\nlibz\t233-r34", folder, 0, 1, &done) == 2 && done == 0);
    assert(lmx_loader_install(Z "\n\n", folder, 0, 1, &done) == 2 && done == 0);
    assert(lmx_loader_install(Z "\nlmx\t", folder, 0, 1, &done) == 2 && done == 0);
    assert(access(FILE_OF("libz"), F_OK) != 0);

    assert(lmx_loader_install(Z, folder, 0, 1, &done) == 0 && done == 1);
    assert(access(FILE_OF("libz"), F_OK) == 0);
    assert(access(FILE_OF("liblmx_sqlite3"), F_OK) != 0);
    assert(access(FILE_OF("liblmx_sys_lz4"), F_OK) != 0);
    assert(lmx_loader_install(SQL "\n" LZ "\n", folder, 0, 1, &done) == 0 && done == 2);
    assert(lmx_loader_install(Z "\n" SQL "\n" LZ, folder, 0, 1, &done) == 0 && done == 3);
    puts("198 modules listed, 1 + 2 installed, retry verified");
    return 0;
}
