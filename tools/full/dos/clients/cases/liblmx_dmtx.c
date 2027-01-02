#include "common.h"
#include "libdmtx/dmtx.h"

int main(void)
{
    DmtxMatrix3 m;
    dmtxMatrix3Identity(m);
    for (int r = 0; r < 3; r++)
        for (int c = 0; c < 3; c++)
            printf("%.0f", m[r][c]);
    return 0;
}
