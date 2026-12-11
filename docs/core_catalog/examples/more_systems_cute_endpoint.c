#include <assert.h>
#include <stdio.h>
#include "cute_net.h"
#include <string.h>

int main(void) {
    cn_endpoint_t first, restored, other;
    char text[128];
    assert(cn_endpoint_init(&first, "127.0.0.1:4000") == 0);
    cn_endpoint_to_string(first, text, sizeof(text));
    assert(strcmp(text, "127.0.0.1:4000") == 0);
    assert(cn_endpoint_init(&restored, text) == 0 && cn_endpoint_equals(first, restored));
    assert(cn_endpoint_init(&other, "127.0.0.1:4001") == 0 && !cn_endpoint_equals(first, other));
    assert(cn_endpoint_init(&other, "invalid") != 0);
    puts("endpoint = 127.0.0.1:4000; port change detected");
    return 0;
}
