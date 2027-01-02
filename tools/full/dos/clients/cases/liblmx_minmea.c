#include "common.h"
#include <pthread.h>
#include "minmea/minmea.h"

int main(void)
{
    printf("%02x", minmea_checksum("$ABC*40"));
    return 0;
}
