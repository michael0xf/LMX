#include <assert.h>
#include <stdio.h>
#include "lmx_ea_libc.h"
#include <string.h>

int main(void) {
    char buffer[] = "prefix:value";
    size_t prefix = lmx_ea_strcspn(buffer, ":");
    assert(prefix == 6);
    size_t remaining = lmx_ea_strlen(buffer) - prefix;
    assert(lmx_ea_memmove(buffer, buffer + prefix + 1, remaining) == buffer);
    assert(lmx_ea_strlen(buffer) == 5 && strcmp(buffer, "value") == 0);
    puts("overlapping move: prefix:value -> value");
    return 0;
}
