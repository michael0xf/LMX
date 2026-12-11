#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "FusionMath.h"

int main(void)
{
    FusionQuaternion q = {.array={0.7071067811865475f,0,0,0.7071067811865475f}};
    FusionEuler angles=FusionQuaternionToEuler(q);
    assert(fabsf(angles.angle.roll)<0.001f);
    assert(fabsf(angles.angle.pitch)<0.001f);
    assert(fabsf(angles.angle.yaw-90.0f)<0.001f);
    puts("roll = 0 deg; pitch = 0 deg; yaw = 90 deg");
    return 0;
}
