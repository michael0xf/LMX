#include "common.h"
#include "nanopb/pb_encode.h"

int main(void)
{
    uint8_t b[16];
    pb_ostream_t s = pb_ostream_from_buffer(b, sizeof b);
    CHECK(pb_encode_varint(&s, 300));
    hex(b, s.bytes_written);
    return 0;
}
