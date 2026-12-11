#include <assert.h>
#include <stdio.h>
#include "mdns.h"
#include <string.h>

int main(void) {
    unsigned char wire[64] = {0};
    char decoded[64];
    size_t offset = 0;
    void *end = mdns_string_make(wire, sizeof(wire), wire, "printer.local.", 14, NULL);
    assert(end == wire + 15 && wire[0] == 7 && wire[8] == 5 && wire[14] == 0);
    mdns_string_t name = mdns_string_extract(wire, 15, &offset, decoded, sizeof(decoded));
    assert(name.length == 14 && memcmp(name.str, "printer.local.", 14) == 0);
    assert(offset == 15);
    puts("mDNS name: printer.local.; wire bytes = 15");
    return 0;
}
