#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "dmtx.h"

int main(void)
{
    unsigned char input[] = "box-42";
    DmtxEncode *encoder = dmtxEncodeCreate();
    DmtxDecode *decoder;
    DmtxRegion *region;
    DmtxMessage *message;
    DmtxTime limit;
    assert(encoder != NULL);
    assert(dmtxEncodeDataMatrix(encoder, 6, input, DmtxFalse) == DmtxPass);
    decoder = dmtxDecodeCreate(encoder->image, 1);
    assert(decoder != NULL);
    limit = dmtxTimeAdd(dmtxTimeNow(), 2000);
    region = dmtxRegionFindNext(decoder, &limit);
    assert(region != NULL);
    message = dmtxDecodeMatrixRegion(decoder, region, DmtxUndefined);
    assert(message != NULL && message->outputIdx == 6 && memcmp(message->output, input, 6) == 0);
    assert(dmtxMessageDestroy(&message) == DmtxPass);
    assert(dmtxRegionDestroy(&region) == DmtxPass);
    assert(dmtxDecodeDestroy(&decoder) == DmtxPass);
    assert(dmtxEncodeDestroy(&encoder) == DmtxPass);
    puts("Data Matrix: box-42");
    return 0;
}
