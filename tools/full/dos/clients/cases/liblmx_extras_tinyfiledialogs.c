#include "common.h"
extern int tfd_quoteDetected(const char *);

int main(void)
{
    printf("%d %d", tfd_quoteDetected("data.txt"), tfd_quoteDetected("data\".txt"));
    return 0;
}
