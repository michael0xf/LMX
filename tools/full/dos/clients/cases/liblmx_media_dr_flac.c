#include "common.h"
#include "dr_libs/dr_flac.h"

int main(void)
{
    unsigned char bytes[42] = {102, 76, 97, 67, 128,       0,   0,  34,
                               16,  0,  16, 0,  [18] = 10, 196, 66, 240};
    drflac *f = drflac_open_memory(bytes, sizeof bytes, 0);
    CHECK(f);
    printf("%u", (unsigned)f->sampleRate);
    drflac_close(f);
    return 0;
}
