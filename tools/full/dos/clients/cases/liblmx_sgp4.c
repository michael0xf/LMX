#include "common.h"
extern bool isLeap(int year);

int main(void)
{
    printf("%d %d", isLeap(2000), isLeap(1900));
    return 0;
}
