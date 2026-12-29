#include <stdint.h>
#include <stdlib.h>
#include <stdio.h>
uint8_t recording;
uint64_t used_blocks;
uint32_t history[3000000];
__attribute__((destructor)) static void dump(void) {
    if (used_blocks > sizeof history / sizeof *history) abort();
    FILE *out = fopen("history.bin", "wb");
    if (!out || fwrite(history, sizeof *history, used_blocks, out) != used_blocks || fclose(out)) abort();
}
