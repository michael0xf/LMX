#include "common.h"
#include "libwebp/src/webp/demux.h"

int main(void)
{
    const uint8_t webp[] =
        "RIFF\x1a\0\0\0WEBPVP8L\x0d\0\0\0\x2f\0\0\0\0\x07\x10\xfd\x8f\xfe\x07\x22\xa2\xff\x01\0";
    WebPData d = {webp, sizeof webp - 1};
    WebPDemuxer *demux = WebPDemux(&d);
    CHECK(demux);
    WebPIterator it;
    CHECK(WebPDemuxGetFrame(demux, 1, &it));
    printf("%d %d", it.width, it.height);
    WebPDemuxReleaseIterator(&it);
    WebPDemuxDelete(demux);
    return 0;
}
