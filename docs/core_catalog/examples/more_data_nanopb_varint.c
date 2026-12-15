#include <assert.h>
#include <stdio.h>
#include <stdint.h>
#include "pb_encode.h"
#include "pb_decode.h"

int main(void)
{
    pb_byte_t bytes[16];
    pb_ostream_t output = pb_ostream_from_buffer(bytes, sizeof bytes);
    pb_istream_t input;
    pb_wire_type_t wire;
    uint32_t field;
    uint64_t value;
    bool eof;
    assert(pb_encode_tag(&output, PB_WT_VARINT, 1));
    assert(pb_encode_varint(&output, 150));
    assert(output.bytes_written == 3 && bytes[0] == 8 && bytes[1] == 150 && bytes[2] == 1);
    input = pb_istream_from_buffer(bytes, output.bytes_written);
    assert(pb_decode_tag(&input, &wire, &field, &eof));
    assert(!eof && wire == PB_WT_VARINT && field == 1);
    assert(pb_decode_varint(&input, &value));
    assert(value == 150 && input.bytes_left == 0);
    puts("field 1: 150; encoded bytes: 3");
    return 0;
}
