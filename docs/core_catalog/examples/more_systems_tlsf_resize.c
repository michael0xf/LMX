#include <assert.h>
#include <stdio.h>
#include "tlsf.h"
#include <stdlib.h>
#include <string.h>

int main(void) {
    void *storage = malloc(8192);
    assert(storage);
    tlsf_t pool = tlsf_create_with_pool(storage, 8192);
    assert(pool);
    char *text = tlsf_malloc(pool, 16);
    assert(text);
    memcpy(text, "saved message", 14);
    char *larger = tlsf_realloc(pool, text, 128);
    assert(larger && strcmp(larger, "saved message") == 0);
    assert(tlsf_block_size(larger) >= 128);
    tlsf_free(pool, larger);
    assert(tlsf_check(pool) == 0);
    tlsf_destroy(pool);
    free(storage);
    puts("TLSF: message preserved after growth");
    return 0;
}
