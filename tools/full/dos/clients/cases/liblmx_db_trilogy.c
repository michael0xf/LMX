#include "common.h"
#include "trilogy/protocol.h"

int main(void)
{
    trilogy_buffer_t b;
    trilogy_builder_t w;
    CHECK(!trilogy_buffer_init(&b, 8));
    CHECK(!trilogy_builder_init(&w, &b, 0));
    CHECK(!trilogy_build_query_packet(&w, "SELECT 42", 9));
    trilogy_builder_finalize(&w);
    hex(b.buff, b.len);
    trilogy_buffer_free(&b);
    return 0;
}
