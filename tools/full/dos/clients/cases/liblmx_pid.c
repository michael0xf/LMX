#include "common.h"
#include "pid/PID.h"

int main(void)
{
    PIDController p = {.Kp = 2, .limMin = -10, .limMax = 10, .T = 1};
    PIDController_Init(&p);
    printf("%.0f", PIDController_Update(&p, 3, 1));
    return 0;
}
