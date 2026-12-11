#include <assert.h>
#include <stdio.h>
#include <stdint.h>
#include "cbor.h"

int main(void)
{
    uint8_t bytes[32];
    CborEncoder encoder, array;
    CborParser parser;
    CborValue root, item;
    int first, second;
    size_t length;
    cbor_encoder_init(&encoder, bytes, sizeof bytes, 0);
    assert(cbor_encoder_create_array(&encoder, &array, 2) == CborNoError);
    assert(cbor_encode_int(&array, 7) == CborNoError && cbor_encode_int(&array, -2) == CborNoError);
    assert(cbor_encoder_close_container_checked(&encoder, &array) == CborNoError);
    length = cbor_encoder_get_buffer_size(&encoder, bytes);
    assert(length == 3 && bytes[0] == 0x82 && bytes[1] == 7 && bytes[2] == 0x21);
    assert(cbor_parser_init(bytes, length, 0, &parser, &root) == CborNoError);
    assert(cbor_value_enter_container(&root, &item) == CborNoError);
    assert(cbor_value_get_int(&item, &first) == CborNoError && first == 7);
    assert(cbor_value_advance(&item) == CborNoError);
    assert(cbor_value_get_int(&item, &second) == CborNoError && second == -2);
    assert(cbor_value_advance(&item) == CborNoError && cbor_value_at_end(&item));
    assert(cbor_value_leave_container(&root, &item) == CborNoError && cbor_value_at_end(&root));
    puts("TinyCBOR array: 7, -2; 3 bytes");
    return 0;
}
