#include <assert.h>
#include <stdio.h>
#include "event2/buffer.h"
#include <stdlib.h>
#include <string.h>

int main(void) {
    struct evbuffer *buffer = evbuffer_new();
    assert(buffer);
    assert(evbuffer_add(buffer, "alpha\r", 6) == 0);
    size_t length = 0;
    assert(evbuffer_readln(buffer, &length, EVBUFFER_EOL_CRLF_STRICT) == NULL);
    assert(evbuffer_add(buffer, "\nbeta\r\n", 7) == 0);
    char *line = evbuffer_readln(buffer, &length, EVBUFFER_EOL_CRLF_STRICT);
    assert(line && length == 5 && strcmp(line, "alpha") == 0);
    free(line);
    line = evbuffer_readln(buffer, &length, EVBUFFER_EOL_CRLF_STRICT);
    assert(line && length == 4 && strcmp(line, "beta") == 0);
    free(line);
    assert(evbuffer_get_length(buffer) == 0);
    evbuffer_free(buffer);
    puts("buffered lines = alpha, beta; remaining = 0");
    return 0;
}
