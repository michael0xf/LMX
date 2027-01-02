#include "common.h"
#include "nestegg/include/nestegg/nestegg.h"

int main(void)
{
    unsigned char buf[] = {0x1a, 0x45, 0xdf, 0xa3, 0x87, 0x42, 0x82, 0x84, 0x77, 0x65, 0x62, 0x6d};
    printf("%d %d", nestegg_sniff_webm(buf, sizeof buf), nestegg_sniff_mkv(buf, sizeof buf));
    return 0;
}
