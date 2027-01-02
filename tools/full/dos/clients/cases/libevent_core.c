#include "common.h"
#include "event2/buffer.h"

int main(void)
{
    struct evbuffer *b = evbuffer_new();
    unsigned char head[] = {0, 255, 1}, out[6];
    CHECK(b);
    CHECK(!evbuffer_add(b, head, 3) && !evbuffer_add(b, "LMX", 3));
    CHECK(evbuffer_remove(b, out, 6) == 6);
    hex(out, 6);
    evbuffer_free(b);
    return 0;
}
