#include "common.h"
#include "cbor.h"

int main(void)
{
    CborEncoder e;
    uint8_t out[64];
    cbor_encoder_init(&e, out, 64, 0);
    CHECK(!cbor_encode_uint(&e, 42));
    hex(out, cbor_encoder_get_buffer_size(&e, out));
    return 0;
}
