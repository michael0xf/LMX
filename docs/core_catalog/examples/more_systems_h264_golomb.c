#include <assert.h>
#include <stdio.h>
#include "h264bsd_vlc.h"
#include "h264bsd_util.h"

int main(void) {
    u8 bytes[] = {0xa6};
    strmData_t stream = {bytes, bytes, 0, 1, 0};
    u32 value = 99;
    for (u32 expected = 0; expected < 3; ++expected) {
        assert(h264bsdDecodeExpGolombUnsigned(&stream, &value) == HANTRO_OK);
        assert(value == expected);
    }
    assert(stream.strmBuffReadBits == 7);
    assert(h264bsdGetBits(&stream, 1) == 0);
    assert(stream.strmBuffReadBits == 8);
    puts("Exp-Golomb values = 0, 1, 2; bits = 7");
    return 0;
}
