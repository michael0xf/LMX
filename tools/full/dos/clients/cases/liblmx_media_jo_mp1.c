#include "common.h"
extern bool jo_read_mp1(const void *, int, short **, int *, int *, int *);

int main(void)
{
    unsigned char data[68] = {0xff, 0xff, 0x10, 0xc0};
    short *pcm = 0;
    int n = 0, hz = 0, ch = 0;
    CHECK(jo_read_mp1(data, sizeof data, &pcm, &n, &hz, &ch) && pcm && n > 0);
    printf("%d", hz);
    free(pcm);
    return 0;
}
