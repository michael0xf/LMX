#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "PID.h"

int main(void)
{
    PIDController pid = {0};
    pid.Kp=2; pid.T=1; pid.tau=1;
    pid.limMin=0; pid.limMax=8; pid.limMinInt=0; pid.limMaxInt=0;
    PIDController_Init(&pid);
    assert(PIDController_Update(&pid,25,20)==8);
    assert(PIDController_Update(&pid,25,24)==2);
    puts("heater commands = 8, 2");
    return 0;
}
