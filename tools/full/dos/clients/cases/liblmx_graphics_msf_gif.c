#include "common.h"
#include "msf_gif/msf_gif.h"

int main(void)
{
    MsfGifState s = {0};
    unsigned char frame[16 * 16 * 4] = {0};
    CHECK(msf_gif_begin(&s, 16, 16));
    CHECK(msf_gif_frame(&s, frame, 5, 16, 64));
    MsfGifResult out = msf_gif_end(&s);
    CHECK(out.data && out.dataSize >= 3);
    fwrite(out.data, 1, 3, stdout);
    msf_gif_free(out);
    return 0;
}
