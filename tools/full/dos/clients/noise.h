#ifndef LMX_CLIENT_NOISE_H
#define LMX_CLIENT_NOISE_H
#include <crt0.h>

/* Exercise disk interrupts collected by the FreeDOS NOISE.SYS driver
   before opening a TLS provider. No bytes from the file seed a generator. */
static int disk_activity(void)
{
    FILE *f = fopen(__crt0_argv[0], "rb");
    if (!f) return 0;
    unsigned char block[512];
    int ok = 1;
    for (int i = 0; i < 1024; ++i) {
        if (fseek(f, (i % 256) * 512L, SEEK_SET) ||
            fread(block, 1, sizeof block, f) != sizeof block) {
            ok = 0;
            break;
        }
    }
    return !fclose(f) && ok;
}
#endif
