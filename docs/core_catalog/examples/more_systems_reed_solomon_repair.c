#include <assert.h>
#include <stdio.h>
#include "correct.h"
#include <string.h>

int main(void) {
    uint8_t message[247];
    for (int i = 0; i < 247; ++i) message[i] = (uint8_t)i;
    uint8_t encoded[255], restored[247];
    correct_reed_solomon *codec = correct_reed_solomon_create(correct_rs_primitive_polynomial_8_4_3_2_0, 1, 1, 8);
    assert(codec);
    assert(correct_reed_solomon_encode(codec, message, 247, encoded) == 255);
    encoded[1] ^= 0x55;
    encoded[249] ^= 0xa3;
    assert(correct_reed_solomon_decode(codec, encoded, 255, restored) == 247);
    assert(memcmp(message, restored, 247) == 0);
    correct_reed_solomon_destroy(codec);
    puts("Reed-Solomon: 2 corrupted bytes repaired");
    return 0;
}
