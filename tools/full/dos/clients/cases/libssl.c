#include "common.h"
#include "noise.h"
#define main openssl_offline
#include "openssl/example.c"
#undef main

int main(void)
{
    CHECK(disk_activity());
    printf("%d ", OPENSSL_init_ssl(0, NULL));
    printf("%d", openssl_offline());
    return 0;
}
