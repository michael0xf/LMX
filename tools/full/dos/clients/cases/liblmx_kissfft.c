#include "common.h"
#include "kissfft/kiss_fft.h"

int main(void)
{
    printf("%d", kiss_fft_next_fast_size(17));
    return 0;
}
