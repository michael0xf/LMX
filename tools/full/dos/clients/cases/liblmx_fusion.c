#include "common.h"
#include "fusion/Fusion/FusionAhrs.h"

int main(void)
{
    FusionAhrs a;
    FusionAhrsInitialise(&a);
    FusionQuaternion q = FusionAhrsGetQuaternion(&a);
    for (int i = 0; i < 4; i++)
        printf("%.0f", q.array[i]);
    return 0;
}
