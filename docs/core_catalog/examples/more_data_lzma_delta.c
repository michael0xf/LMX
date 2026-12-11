#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "Delta.h"

int main(void)
{
    Byte state[DELTA_STATE_SIZE];
    Byte samples[] = {10, 13, 16, 19};
    const Byte original[] = {10, 13, 16, 19};
    Delta_Init(state);
    Delta_Encode(state, 1, samples, sizeof samples);
    assert(samples[0] == 10 && samples[1] == 3 && samples[2] == 3 && samples[3] == 3);
    Delta_Init(state);
    Delta_Decode(state, 1, samples, sizeof samples);
    assert(memcmp(samples, original, sizeof samples) == 0);
    puts("delta: 10, 3, 3, 3; restored 4 samples");
    return 0;
}
