#include "common.h"
extern int evthread_use_pthreads(void);

int main(void)
{
    printf("%d", evthread_use_pthreads());
    return 0;
}
