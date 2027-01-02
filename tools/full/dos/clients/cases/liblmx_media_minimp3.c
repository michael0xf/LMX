#include "common.h"
#include "minimp3/minimp3_ex.h"

int main(void)
{
    unsigned char mp3[417 * 3] = {0};
    for (int i = 0; i < 3; i++)
        memcpy(mp3 + i * 417, "\xff\xfb\x90\0", 4);
    printf("%d", mp3dec_detect_buf(mp3, sizeof mp3));
    return 0;
}
