#include <assert.h>
#include <stdio.h>
#include "nestegg/nestegg.h"

int main(void) {
    const unsigned char header[] = {0x1a,0x45,0xdf,0xa3,0x87,0x42,0x82,0x84,'w','e','b','m'};
    assert(nestegg_sniff_webm(header, sizeof(header)) == 1);
    assert(nestegg_sniff_mkv(header, sizeof(header)) == 0);
    assert(nestegg_sniff_webm(header, 4) == 0);
    puts("EBML DocType: WebM accepted, Matroska rejected");
    return 0;
}
